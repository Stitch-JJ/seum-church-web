import os,re,html,urllib.parse as U,subprocess,time,collections
R='/home/claude/seum-church-web'; from build import P
bad=[];n=0;ext=set()
for s in ['']+list(P):
    d=os.path.join(R,s); t=open(d+'/index.html').read(); ids=set(re.findall(r'id="([^"]+)"',t))
    if '@/' in t.replace('youtube.com/@',''): bad.append((s,'@/'))
    for x in re.findall(r'(?:href|src|action)="([^"]+)"',t):
        x=html.unescape(x)
        if re.match(r'https?:',x): ext.add(x); continue
        if re.match(r'(tel|mailto|data):',x): continue
        a,_,h=x.partition('#'); n+=1; q=os.path.normpath(os.path.join(d,a.split('?')[0])) if a else d
        if not os.path.exists(q) or (os.path.isdir(q) and not os.path.exists(q+'/index.html')): bad.append((s,x))
        elif h and h!='visit':
            u=open((q+'/index.html') if os.path.isdir(q) else q).read()
            if f'id="{h}"' not in u: bad.append((s,x))
print('안쪽 링크',n,'문제',bad)
for x in sorted(ext):
    if 'ytimg' in x or 'gstatic' in x: continue
    c=subprocess.run(['curl','-s','-L','-o','/dev/null','-m','12','-w','%{http_code}',x],capture_output=True,text=True).stdout
    if c!='200': print(c,x[:90])
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['python3','-m','http.server','8799'],cwd=R,stdout=-3,stderr=-3); time.sleep(1); B='http://localhost:8799/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',proxy={'server':os.environ['HTTPS_PROXY'],'bypass':'localhost'},args=['--ignore-certificate-errors']); er=[]
    for w in (1440,768,360):
        g=b.new_page(viewport={'width':w,'height':800}); g.on('pageerror',lambda e:er.append(str(e)[:120]))
        for s in ['']+list(P):
            g.goto(B+s+('/' if s else ''),wait_until='domcontentloaded'); 
            o=g.evaluate("(()=>{const W=innerWidth;return [document.documentElement.scrollWidth-W,[...document.querySelectorAll('.pg *,.sh *')].filter(e=>e.getBoundingClientRect().right>W+1&&getComputedStyle(e).visibility!='hidden').length]})()")
            if o[0]>0 or o[1]>0: print('넘침',w,s,o)
    g.goto(B); g.click('#mm-open'); g.wait_for_timeout(600); g.click('.mm-m summary >> nth=3'); g.screenshot(path='/tmp/a.png'); g.click('.mm-m details[open] a >> nth=2'); g.wait_for_timeout(400); print(g.url)
    g.set_viewport_size({'width':1440,'height':900}); g.goto(B); g.hover('.sh-g >> nth=3'); g.wait_for_timeout(500); g.screenshot(path='/tmp/b.png'); g.click('#mm-open'); g.wait_for_timeout(500); g.screenshot(path='/tmp/c.png'); g.fill('.mm-s input','유아세례'); g.keyboard.press('Enter'); g.wait_for_timeout(1200); print(g.url,g.inner_text('#sr')[:260]); g.screenshot(path='/tmp/d.png')
    g.goto(B+'#visit'); g.wait_for_timeout(1200); print('동선 창',g.evaluate("document.getElementById('visit-modal').classList.contains('open')"))
    g.goto(B+'teachings/'); g.click('[data-v]'); g.wait_for_timeout(4000); print('영상',g.evaluate("document.querySelector('.pg iframe').src")); g.screenshot(path='/tmp/e.png')
    g.goto(B+'visit/'); g.evaluate("document.querySelector('.map').scrollIntoView()"); g.wait_for_timeout(4000); g.screenshot(path='/tmp/f.png'); print('오류',er)
sv.kill()
from PIL import Image
c=Image.new('RGB',(1900,1250),'red')
for n,x,y,w in (('b',0,0,820),('c',830,0,820),('d',0,520,600),('e',610,520,520),('f',1140,520,520),('a',1660,0,238)): i=Image.open(f'/tmp/{n}.png').convert('RGB'); c.paste(i.resize((w,i.height*w//i.width),Image.LANCZOS),(x,y))
c.save('/tmp/n.jpg',quality=88)
