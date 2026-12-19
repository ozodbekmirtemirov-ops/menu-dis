import sys, json, subprocess, os
from playwright.sync_api import sync_playwright
mode=sys.argv[1]; out=sys.argv[2]
srv=subprocess.Popen([sys.executable,"-m","http.server","8765"],cwd=os.path.dirname(os.path.abspath(__file__)),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
import time; time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.on("console",lambda m: print("console:",m.text)); pg.on("pageerror",lambda e: print("ERR",e))
    pg.goto("http://localhost:8765/scene.html"); pg.wait_for_function("window.READY===true",timeout=60000)
    B=pg.evaluate("window.BOUNDS"); D=pg.evaluate("window.DUR")
    if mode=="preview":
        os.makedirs(out,exist_ok=True)
        for i,(a,b2) in enumerate(B):
            for f in (0.15,0.75):
                t=a+(b2-a)*f; pg.evaluate(f"setT({t})"); pg.screenshot(path=f"{out}/p{i:02d}_{int(f*100)}.jpg",type="jpeg",quality=80)
    else:
        os.makedirs(out,exist_ok=True); n=int(D*30)
        for k in range(n):
            t=k/30; i=pg.evaluate(f"setT({t})")
            if i==int(os.environ.get("AD","6")): continue
            pg.screenshot(path=f"{out}/f{k:05d}.jpg",type="jpeg",quality=92)
            if k%150==0: print(k,n,flush=True)
    print(json.dumps(B))
    b.close()
srv.terminate()
