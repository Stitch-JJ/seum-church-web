import threading,http.server,functools,sys
from playwright.sync_api import sync_playwright
from PIL import Image
R='/home/claude/seum-church-web'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R)); threading.Thread(target=s.serve_forever,daemon=True).start()
U=f'http://127.0.0.1:{s.server_port}/'
import os
V={'member':'today read news flock me offering receipt prayer install bell','leader':'today attend','team':'budget spend mine','pastor':'board report inbox write more','money':'cash approve pay receipts'}
def sheet(fs,w,out,cols):
    I=[Image.open(f).convert('RGB') for f in fs]; I=[i.resize((w,int(i.height*w/i.width))) for i in I]; rows=[I[k:k+cols] for k in range(0,len(I),cols)]
    H=sum(max(i.height for i in r)+10 for r in rows); c=Image.new('RGB',((w+10)*cols,H),'red'); y=0
    for r in rows:
        for k,i in enumerate(r): c.paste(i,(k*(w+10),y))
        y+=max(i.height for i in r)+10
    c.save(out,quality=85); print(out,c.size)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',proxy={'server':os.environ['HTTPS_PROXY'],'bypass':'127.0.0.1'},args=['--ignore-certificate-errors'])
    err=[]
    for W,h in ((390,844),(1280,800)):
        g=b.new_page(viewport={'width':W,'height':h}); g.on('pageerror',lambda e:err.append(str(e))); g.on('console',lambda m:m.type=='error' and err.append(m.text))
        fs=[]
        g.goto(U+'app/'); g.wait_for_timeout(1200)
        for r,vs in V.items():
            for v in vs.split():
                g.evaluate(f"location.hash='#{r}/{v}'"); g.wait_for_timeout(130)
                o=g.evaluate("document.documentElement.scrollWidth"); 
                if o>W: print('넘침',W,r,v,o)
                f=f'/tmp/a_{W}_{r}_{v}.png'; g.screenshot(path=f,full_page=True); fs.append(f)
        g.evaluate("location.hash='#member/login'"); g.wait_for_timeout(150); g.screenshot(path=f'/tmp/a_{W}_login.png',full_page=True); fs.insert(0,f'/tmp/a_{W}_login.png')
        sheet(fs[:12],300 if W<500 else 620,f'/tmp/s1_{W}.jpg',6 if W<500 else 3); sheet(fs[12:],300 if W<500 else 620,f'/tmp/s2_{W}.jpg',7 if W<500 else 3)
        g.close()
    print('오류',err)
