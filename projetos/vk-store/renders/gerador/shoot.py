import asyncio, sys, json, subprocess, time
from playwright.async_api import async_playwright
jobs = json.load(open(sys.argv[1]))
async def main():
    srv = subprocess.Popen(["python3","-m","http.server","8765","--bind","127.0.0.1"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
            for name, qs in jobs.items():
                w = int(dict(x.split("=") for x in qs.split("&")).get("w",1200)); h=int(dict(x.split("=") for x in qs.split("&")).get("h",1200))
                pg = await b.new_page(viewport={"width":w,"height":h})
                msgs=[]; pg.on("console", lambda m: msgs.append(m.text)); pg.on("pageerror", lambda e: msgs.append(str(e)))
                await pg.goto(f"http://127.0.0.1:8765/scene.html?{qs}")
                try:
                    await pg.wait_for_function("window.done===true", timeout=60000)
                except Exception as e:
                    print(name, "FAIL", msgs[:5]); await pg.close(); continue
                await pg.screenshot(path=f"out/{name}.png", omit_background=True)
                print(name, "ok", msgs[:2]); await pg.close()
            await b.close()
    finally:
        srv.terminate()
asyncio.run(main())
