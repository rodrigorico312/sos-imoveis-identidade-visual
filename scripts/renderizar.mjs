/**
 * Exporta as artes e os HTML estáticos em Edge ou Chromium instalado.
 * SOS_PLAYWRIGHT_PATH recebe o caminho do pacote playwright-core, se necessário.
 * SOS_BROWSER_PATH aponta para o executável já instalado.
 */
import { readFile, writeFile, mkdir } from "node:fs/promises";
import { resolve, dirname, join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";

const root = fileURLToPath(new URL("../", import.meta.url));
const require = createRequire(import.meta.url);
const { chromium } = require(process.env.SOS_PLAYWRIGHT_PATH || "playwright-core");
const browser = await chromium.launch({
  executablePath: process.env.SOS_BROWSER_PATH,
  headless: true,
  args: ["--disable-background-networking", "--disable-component-update", "--no-first-run"]
});
const jobMode = process.argv[2] || "all";
const reportPath = process.argv[3];
const results = [];

async function localJson(rel, fallback = []) {
  try { return JSON.parse(await readFile(join(root, rel), "utf8")); }
  catch (error) { if (error.code === "ENOENT") return fallback; throw error; }
}

async function prepare(output) {
  const dest = resolve(root, output);
  await mkdir(dirname(dest), { recursive: true });
  return dest;
}

async function settled(page) {
  return await page.evaluate(async () => {
    await document.fonts.ready;
    await Promise.all(Array.from(document.images, image => image.decode().catch(() => {})));
    return {
      broken: Array.from(document.images).filter(img => !img.naturalWidth).map(img => img.getAttribute("src")),
      font: document.fonts.check('600 30px "Instrument Sans"', "Imobiliária, reformas, manutenção")
    };
  });
}

async function vectorAsset(page, job) {
  if (!job.arquivo) return;
  const ext = job.arquivo.split(".").at(-1);
  const art = await readFile(join(root, job.fonte), "utf8");
  const viewport = { width: job.largura, height: job.altura };
  await page.setViewportSize(viewport);
  const printSize = job.mm ? 'size:' + job.mm[0] + 'mm ' + job.mm[1] + 'mm' : "size:auto";
  const content = '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><style>@page{' + printSize +
    ';margin:0}html,body{margin:0;padding:0;overflow:hidden}svg{width:100%;height:100%;display:block}@media print{html,body{width:100%;height:100%}}</style>' +
    '<body>' + art + '</body></html>';
  await page.setContent(content, { waitUntil: "load" });
  const render = await settled(page);
  const bounds = await page.evaluate(() => {
    const art = document.querySelector("svg");
    const { width, height } = art.viewBox.baseVal;
    return Array.from(art.querySelectorAll("text")).map(t => {
      const b = t.getBBox();
      return [t.textContent, b.x, b.y, b.x + b.width, b.y + b.height];
    }).filter(b => b[1] < -1 || b[2] < -1 || b[3] > width + 1 || b[4] > height + 1);
  });
  const dest = await prepare(job.arquivo);
  if (ext === "pdf") {
    await page.pdf({ path: dest, preferCSSPageSize: true, printBackground: true,
      width: job.mm[0] + "mm", height: job.mm[1] + "mm" });
  } else if (ext === "jpg") {
    await page.screenshot({ path: dest, type: "jpeg", quality: 88 });
  } else {
    await page.screenshot({ path: dest, omitBackground: true });
  }
  results.push({ file: job.arquivo, bounds, ...render });
}

async function htmlAsset(page, job) {
  await page.setViewportSize({ width: job.width || 1200, height: job.height || 800 });
  await page.goto(pathToFileURL(resolve(root, job.source)).href, { waitUntil: "load" });
  const render = await settled(page);
  const result = await page.evaluate(() => {
    const html = document.documentElement;
    return {
      width: html.clientWidth,
      scroll: html.scrollWidth,
      pages: Array.from(document.querySelectorAll(".print-page")).map((s, i) => {
        const area = s.getBoundingClientRect();
        const body = s.querySelector(".page-body");
        const bodyBottom = body ? body.getBoundingClientRect().bottom : 0;
        const footer = s.querySelector(".page-footer");
        const footerTop = footer ? footer.getBoundingClientRect().top - area.top : null;
        return { page: i + 1, content: bodyBottom - area.top, footer: footerTop,
          scroll: s.scrollHeight, height: s.clientHeight };
      }),
      links: Array.from(document.querySelectorAll('a[href^="#"]')).filter(a => a.hash && !document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a => a.hash)
    };
  });
  const out = await prepare(job.output);
  if (job.output.endsWith(".pdf")) {
    await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  } else {
    await page.screenshot({ path: out, fullPage: !!job.fullPage, type: "png" });
  }
  const flow = {};
  if (job.source.endsWith("referencia-interface.html")) {
    const navigation = page.getByRole("navigation", { name: "Navegação principal" });
    const ids = ["venda", "aluguel", "reformas", "manutencao", "contato"];
    for (const id of ids) {
      await navigation.locator('a[href="#' + id + '"]').click();
      if (new URL(page.url()).hash !== "#" + id) throw new Error("Navegação local falhou: " + id);
    }
    flow.anchors = ids.length;
  }
  if (await page.locator("#edit").count()) {
    await page.getByRole("button", { name: "Editar campos" }).click();
    const field = page.locator("[data-editable]").first();
    await field.fill("Preenchimento de prova local");
    const downloadPromise = page.waitForEvent("download");
    await page.getByRole("button", { name: "Salvar cópia HTML" }).click();
    const download = await downloadPromise;
    const contents = await readFile(await download.path(), "utf8");
    if (!contents.includes("Preenchimento de prova local")) throw new Error("Campo preenchido ausente na cópia");
    flow.editableCopy = true;
  }
  results.push({ file: job.output, ...render, ...result, flow });
}

try {
  const context = await browser.newContext({ deviceScaleFactor: 1 });
  await context.route("**/*", async route => {
    const url = route.request().url();
    if (url.startsWith("http:") || url.startsWith("https:")) await route.abort();
    else await route.continue();
  });
  const page = await context.newPage();
  if (jobMode === "art" || jobMode === "all") {
    for (const job of await localJson("scripts/artes.json")) await vectorAsset(page, job);
  }
  if (jobMode === "html" || jobMode === "all") {
    for (const job of await localJson("scripts/html.json")) await htmlAsset(page, job);
  }
} finally {
  await browser.close();
}
if (reportPath) await writeFile(reportPath, JSON.stringify(results, null, 2) + "\n");
const problems = results.filter(r => r.broken.length || r.bounds?.length || r.links?.length ||
  r.scroll > r.width || r.pages?.some(p => p.scroll > p.height + 1 || (p.footer !== null && p.content > p.footer - 5)));
console.log(JSON.stringify({ rendered: results.length, problems }, null, 2));

