# 원문처럼 차분한 필름 색으로 맞추기
import cv2,numpy as np,subprocess,glob,os
from PIL import Image,ImageOps
O='/home/claude/seum-church-web/assets/img/f/'; os.makedirs(O,exist_ok=True)
D='/tmp/claude-tool-results/614196b0-c29b-5c1c-8fb1-f0052bcf130f/'
IDS={l.split()[0]+str(k):p for l in open('/tmp/us2/l.txt') if l.strip() for k,p in enumerate(l.split()[1:])}
def film(a,sat=.8,gain=.9,warm=0):
    h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV); h[...,1]=cv2.convertScaleAbs(h[...,1],alpha=sat); a=cv2.cvtColor(h,cv2.COLOR_HSV2RGB)
    x=np.linspace(0,1,256); c=(.035+.965*x**1.08)*gain
    L=[c*(1+.02+warm)-.012*(1-x),c,c*(1-.02-warm)+.022*(1-x)]
    return cv2.merge([cv2.LUT(a[...,k],np.clip(L[k]*255,0,255).astype(np.uint8)) for k in range(3)])
def sv(n,a,w=2300):
    if a.shape[1]>w: a=cv2.resize(a,(w,round(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_AREA)
    Image.fromarray(a).save(O+n+'.webp',quality=82); print(n,a.shape[1],a.shape[0],os.path.getsize(O+n+'.webp')//1024,end='  ')
def P(f): return np.array(ImageOps.exif_transpose(Image.open(f)).convert('RGB'))
def us(k):
    f=f'/tmp/us2/{k}_big.jpg'
    if not os.path.exists(f): subprocess.run(['curl','-s','-m','90','-o',f,f'https://images.unsplash.com/photo-{IDS[k]}?w=2400&q=88&fm=jpg'],check=True)
    return P(f)
S=dict(give1=('A3',.85,.92),give2=('B4',.75,.82),give3=('C1',.75,1.05),serve=('D4',.8,1.0),events=('G4',.8,.85),prayer=('E0',.8,1.0),compassion=('F5',.7,1.0),youngadults=('H2',.75,.8),youth=('K5',.75,.85),community=('I4',.85,.95),music=('J0',.8,.9),kids=('Q9',.75,.9),infants=('Q0',.75,.85),baptism=('M8',.8,1.0),pathway=('O8',.75,.95),missions=('N1',.75,.92),culture=('P5',.8,1.05),welcome=('P7',.85,1.0))
if __name__=='__main__':
    for n,(k,s,g) in S.items(): sv(n,film(us(k),s,g))
    R=lambda k:P(glob.glob(D+f'*{k}.jpg')[0])
    sv('prayer',film(us('E0'),.8,1.0)[:,::-1].copy())
    a=R('9fd32b5d'); sv('gather',film(a[1500:2900],.85,.82))
    a=R('0efdc297'); sv('school',film(a[1300:2700],.75,.85))
    a=R('da1b8587'); sv('childcare',film(a[1500:2900],.75,.85,.02))
    a=R('d84836c8'); sv('elementary',film(a[1650:3050],.75,.88))
    a=R('adfbe324'); sv('dining',film(a[1450:2850],.8,.9))
    a=R('aac6c4bc'); sv('lobby',film(a[1150:2550],.8,.85))
    a=P('/home/claude/seum-church-web/assets/img/word.webp'); sv('family',film(a,.85,.95))
    a=P('/home/claude/bt/2010.webp'); sv('bible',film(a,.85,1.0))
    a=P('/home/claude/seum-church-web/assets/img/eth3_hero.webp'); sv('house',film(a[:1180],.75,.88))
    a=P('/home/claude/seum/hi/cafe.png'); sv('cafe',film(a,.8,.85))
