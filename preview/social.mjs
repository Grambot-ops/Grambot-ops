import { chromium } from "playwright-core";
import { mkdirSync } from "node:fs";
mkdirSync("social", { recursive: true });
const exe = process.env.CHROME_PATH ?? process.env.HOME + "/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell";
const repos = [
  ["RAG-Tutorial", "Learn RAG by building it in Rust: long-context, hybrid vector search and multimodal, all local in Docker.", "rust,docker,linux"],
  ["PersonaForge", "The source of mmt-labs.be: a pre-rendered, bilingual portfolio, deployed through GitHub Actions.", "react,ts,vite,tailwind,githubactions"],
  ["REACT-SEC-OPS", "A secure three-tier app on AWS, with the core infrastructure in OpenTofu.", "react,nodejs,postgres,aws,docker"],
  ["bicep-flex", "A Flask app on Azure with Bicep: private subnet, load balancer, pull-only registry access.", "flask,py,azure,docker"],
];
const b = await chromium.launch({ executablePath: exe });
const p = await b.newPage({ viewport: { width: 1280, height: 640 } });
for (const [name, desc, icons] of repos) {
  const q = new URLSearchParams({ name, desc, icons });
  await p.goto(`http://127.0.0.1:4321/social.html?${q}`, { waitUntil: "networkidle" });
  await p.waitForSelector("body[data-ready]");
  await p.screenshot({ path: `social/${name}.png` });
}
await b.close();
