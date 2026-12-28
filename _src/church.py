# 우리 교회 사진 (2026-12-28 오후 사용자 요청)
from film import *
import cv2
D='/tmp/claude-tool-results/614196b0-c29b-5c1c-8fb1-f0052bcf130f/'; BT='/home/claude/bt/'
R=lambda k:P(glob.glob(D+f'*{k}.jpg')[0]); two=lambda a,b:np.hstack([P(BT+a+'.webp'),P(BT+b+'.webp')])
def blur(a,x0,y0,x1,y1,s=14): a[y0:y1,x0:x1]=cv2.GaussianBlur(a[y0:y1,x0:x1],(0,0),s)
def card(n,a,x0,y0,w,r=1.25):
    h=int(w/r); c=a[y0:y0+h,x0:x0+w]; sv(n+'-s',c,900)
if __name__=='__main__':
    m=R('4f35cca2'); f=film(m,.9,.95,.01); sv('community',f[1440:3260]); card('community',f,150,1420,2650)
    k=R('9c880037').copy(); blur(k,2270,2330,2400,2480); blur(k,1630,2040,1720,2130); blur(k,1040,1970,1120,2070); blur(k,2660,2090,2740,2190)
    f=film(k,.88,.95); sv('elementary',f[1620:3320]); card('kids',f,0,1560,3000)
    k=R('18fc3594').copy(); blur(k,1640,790,2060,1010,16); f=film(k,.88,1.0); sv('kids',f[780:2720])
    s=R('4bd4ac77'); f=film(s,.88,.95); sv('serve',f[1150:2950]); card('serve',f,550,1200,2450)
    t=two('5630','5631'); f=film(t,.85,.95); sv('infants',f); a=f[250:1380,480:1390]; sv('serve-a',a,900)
    c=film(P(BT+'5030.webp'),.85,.95); sv('serve-b',c[330:880,560:1300],900)
    a=two('5020','5021'); sv('about',film(a,.85,.95))
    v=film(P(BT+'5590.webp'),.85,.95); card('vow',v,60,150,1190)
    b=film(P('/home/claude/bt/2010.webp'),.85,1.0); card('bible',b,150,120,1500)
    x='/tmp/us3/v.jpg'
    if not os.path.exists(x): subprocess.run(['curl','-s','-m','90','-o',x,'https://images.unsplash.com/photo-1599059813005-11265ba4b4ce?w=2400&q=88&fm=jpg'],check=True)
    v=film(P(x),.8,1.05); sv('compassion',v); card('compassion',v,200,20,1850)
