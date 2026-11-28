import { chromium } from "playwright-core";
const exe = process.env.CHROME_PATH ?? process.env.HOME + "/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell";
const b = await chromium.launch({ executablePath: exe });
for (const scheme of ["dark", "light"]) {
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, colorScheme: scheme });
  await p.goto("http://127.0.0.1:4321/readme.html", { waitUntil: "networkidle" });
  await p.waitForTimeout(2500);
  await p.screenshot({ path: `shot-${scheme}.png`, fullPage: true });
}
await b.close();
