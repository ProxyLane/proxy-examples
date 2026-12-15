/**
 * Minimal Stagehand v3 local browser example with sticky residential proxy authentication.
 *
 * Install:
 *   npm install @browserbasehq/stagehand
 *
 * Environment variables:
 *   PROXY_SERVER    Proxy origin (e.g. http://<HOST>:<PORT>)
 *   PROXY_USERNAME  Sticky session username (keep one IP across multi-step agent actions)
 *   PROXY_PASSWORD  Proxy password
 *   NO_PROXY        Keep set to "localhost,127.0.0.1,::1" so local CDP sockets bypass the proxy
 *
 * Guide: https://proxylane.dev/blog/stagehand-proxy-typescript
 */

import { Stagehand } from "@browserbasehq/stagehand";

async function main(): Promise<void> {
  const server = (process.env.PROXY_SERVER ?? "").trim();
  if (!server) {
    console.error("Set PROXY_SERVER in your environment (e.g. http://<HOST>:<PORT>).");
    process.exit(2);
  }

  process.env.NO_PROXY = process.env.NO_PROXY || "localhost,127.0.0.1,::1";

  const stagehand = new Stagehand({
    env: "LOCAL",
    localBrowserLaunchOptions: {
      headless: true,
      args: ["--webrtc-ip-handling-policy=disable_non_proxied_udp"],
      proxy: {
        server,
        username: process.env.PROXY_USERNAME || undefined,
        password: process.env.PROXY_PASSWORD || undefined,
        bypass: "localhost,127.0.0.1",
      },
    },
  });

  await stagehand.init();
  try {
    const page = stagehand.context.pages()[0] ?? (await stagehand.context.newPage());
    const target = process.env.TARGET_URL || "https://api.ipify.org?format=json";
    await page.goto(target, { waitUntil: "domcontentloaded" });
    const text = await page.locator("body").innerText();
    console.log(JSON.stringify({ target, body: text.trim() }, null, 2));
  } finally {
    await stagehand.close();
  }
}

main().catch((err) => {
  console.error(err instanceof Error ? err.message : String(err));
  process.exit(1);
});
