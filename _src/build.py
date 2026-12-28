import json,re,html,os,shutil
ROOT='/home/claude/seum-church-web/'; V=json.load(open('/home/claude/site/vid.json'))
YT='https://www.youtube.com/@seumch3927'; TEL='031-865-0091'; NV='https://map.naver.com/p/search/%EC%96%91%EC%A3%BC%20%EC%84%B8%EC%9B%80%EA%B5%90%ED%9A%8C'; KK='https://map.kakao.com/?q=%EC%96%91%EC%A3%BC%20%EC%84%B8%EC%9B%80%EA%B5%90%ED%9A%8C'; ADDR='경기도 양주시 고덕로 139번길 36-6'; GM='https://maps.google.com/maps?q=%EA%B2%BD%EA%B8%B0%EB%8F%84%20%EC%96%91%EC%A3%BC%EC%8B%9C%20%EA%B3%A0%EB%8D%95%EB%A1%9C139%EB%B2%88%EA%B8%B8%2036-6&hl=ko&z=16&output=embed'
L_SUN='PLEM0xf_nMwerzfqepDUvaYi8OiU3DfjfB'; L_WED='PLEM0xf_nMwerLGdwtnkyZTIAQtzT_uXYX'
MENU=[('About','교회소개',[('about','비전과 핵심 가치'),('vision','비전 선언문'),('pastor','담임목사'),('staff','섬기는 분들'),('tour','교회 둘러보기 (3D)'),('visit','오시는 길'),('faq','자주 묻는 질문'),('access','편의 안내')]),
('Gather','예배',[('welcome','처음 오셨나요?'),('gather','주일예배'),('prayer','기도회'),('music','찬양'),('give','드림')]),
('Teachings','말씀',[('teachings','말씀 모두 보기'),('sunday','주일예배 말씀'),('wednesday','수요기도회 말씀'),('special','특별예배'),('praise','찬양 기도회')]),
('Next Gen','다음세대',[('kids','다음세대 안내'),('infants','영아부'),('preschool','유치부'),('elementary','아동부'),('youth','청소년부 ‘하다’'),('youngadults','청년대학부'),('family','가정과 함께'),('childcare','세움 선교원'),('school','세움기독학교')]),
('Grow','양육과 공동체',[('pathway','신앙의 길'),('courses','삶 공부'),('first-steps','믿음이 궁금하신 분'),('baptism','세례'),('community','목장')]),
('Serve','섬김과 선교',[('serve','섬김의 자리'),('compassion','이웃 섬김과 국내선교'),('missions','해외선교'),('culture','문화선교')]),
('News','소식',[('events','모임과 일정'),('news','세움 소식'),('bulletin','주보')])]
NAME={s:k for _,_,l in MENU for s,k in l}
P={}
def head(r):
    t=lambda s:f'{r}{s}/'
    nav=''.join(f'<div class="sh-g"><a href="{t(l[0][0])}">{ko}</a><div class="sh-d">'+''.join(f'<a href="{t(s)}">{k}</a>' for s,k in l)+'</div></div>' for en,ko,l in MENU)
    full=''.join(f'<div><h2><b lang="en">{en}</b><small>{ko}</small></h2>'+''.join(f'<a href="{t(s)}">{k}</a>' for s,k in l)+'</div>' for en,ko,l in MENU)
    mob=''.join(f'<details><summary><b lang="en">{en}</b><small>{ko}</small></summary><div>'+''.join(f'<a href="{t(s)}">{k}</a>' for s,k in l)+'</div></details>' for en,ko,l in MENU)
    logo=f'<a class="sh-logo" href="{r or "./"}" aria-label="세움교회 첫 화면"><img src="{r}assets/img/logo-white.png" alt="세움교회" width="170" height="46"></a>'
    return f'''<!--머리글--><div class="sh" role="banner"><div class="sh-in">{logo}<div class="sh-nav" role="navigation" aria-label="주 메뉴">{nav}</div><button type="button" class="sh-btn" id="mm-open" aria-expanded="false" aria-controls="mm" aria-label="전체메뉴 열기"><i></i><span>전체메뉴</span></button></div></div>
<div class="mm" id="mm" role="dialog" aria-modal="true" aria-label="전체메뉴"><div class="mm-top">{logo}<button type="button" class="mm-x" id="mm-close" aria-label="전체메뉴 닫기"></button></div><div class="mm-in"><form class="mm-s" action="{r}search/" role="search"><input name="q" type="search" aria-label="찾을 말" placeholder="무엇을 찾으세요?"><button>찾기</button></form><div class="mm-g">{full}</div><div class="mm-m">{mob}</div><div class="mm-q"><a href="tel:{TEL}">전화 {TEL}</a><a href="{t('visit')}">오시는 길</a><a href="{YT}" target="_blank" rel="noopener">유튜브</a></div></div></div><!--머리글 끝-->'''
def foot(r):
    G=[(MENU[0][0],MENU[0][2]),(MENU[1][0],MENU[1][2]),(MENU[3][0],MENU[3][2]),('Grow & Serve',MENU[4][2]+MENU[5][2]),('Teachings & News',MENU[2][2]+MENU[6][2]+[('search','찾기')])]
    return f'''<!--아래글--><footer class="sf" id="footer"><div class="sf-in"><div class="sf-g">'''+''.join(f'<div><h2 lang="en">{e}</h2>'+''.join(f'<a href="{r}{s}/">{k}</a>' for s,k in l)+'</div>' for e,l in G)+f'''</div><div class="sf-b"><p>대한예수교장로회(통합) 양주 세움교회<br>담임목사 이진행</p><p>{ADDR} (덕계동)<br><a href="tel:{TEL}">{TEL}</a>, <a href="mailto:seumch.org@gmail.com">seumch.org@gmail.com</a></p><p><a href="{NV}" target="_blank" rel="noopener">네이버 지도</a>, <a href="{KK}" target="_blank" rel="noopener">카카오맵</a><br><a href="{YT}" target="_blank" rel="noopener">유튜브</a></p></div><p class="sf-c">© 2027 양주 세움교회</p></div></footer><!--아래글 끝-->'''
# --- 조각
T=lambda en,ko,h='h2':f'<{h}><b lang="en">{en}</b><small>{ko}</small></{h}>'
def pic(n,alt): return f'<img src="@/assets/img/f/{n}-s.webp?v=3" alt="{alt}" loading="lazy">'
class HH(str): pass
def H(en,ko,lead='',img=None,btn=''):
    bt=f'<div class="btns">{btn}</div>' if btn else ''
    x=f'<div>{T(en,ko,"h1")}'+(f'<p class="lead">{lead}</p>' if lead else '')+bt+'</div>'
    o=HH(f'<section class="h0"><div class="w">{x}</div></section>'); o.x=x
    if img: n,a=img; o.two=f'<section class="h0 two"><div class="w">{x}<img src="@/assets/img/{n if "/" in n else "p/"+n}.webp?v=1" alt="{a}" fetchpriority="high"></div></section>'
    return o
FB=lambda n,alt,inner,c='':f'<section class="fb {c}"><img src="@/assets/img/f/{n}.webp?v=3" alt="{alt}"'+(' fetchpriority="high"' if 'top' in c else '')+f'><div class="w"><div class="fi">{inner}</div></div></section>'
# 원문의 사진 자리: 흰 제목 아래 화면 가득한 사진, 오른쪽에 큰 글씨
PH={'gather':('예배를 기다리는 4층 본당 의자','Come as you are','오신 모습 그대로 환영합니다'),'welcome':('따뜻한 불이 켜진 창가 자리','We are glad you are here','와 주셔서 반갑습니다'),'visit':('파란 하늘 아래 세움교회 건물','See you in Yangju','양주시 덕계동에서 만나요','house'),'access':('4층 본당 앞 로비','Come with ease','편하게 오세요','lobby'),
'prayer':('해 질 녘 고개 숙인 사람의 옆모습','Everyone is welcome','누구나 오실 수 있습니다'),'kids':('여름성경학교에서 찬양하는 아이들과 선생님','Growing in faith','믿음 안에서 함께 자랍니다'),'infants':('아기들과 함께 손뼉 치며 찬양하는 선생님과 부모','First steps of faith','믿음의 첫걸음을 함께합니다'),'preschool':('햇살이 드는 선교원 교실','Learning to follow','말씀을 따라 자랍니다','childcare'),'elementary':('선생님 말씀을 듣는 아이들의 뒷모습','Fruit of the Spirit','성령의 열매를 맺으며'),
'youth':('건물 앞 농구대','Everything through Him','예수님 안에서 무엇이든 다 하다!'),'youngadults':('나뭇가지 사이로 보이는 벽돌집과 하늘','Walk together','함께 걷는 청년들'),'family':('본당에서 함께 예배하는 성도들의 뒷모습','Worship side by side','온 가족이 나란히 예배합니다'),'childcare':('세움 선교원 교실','A place to grow','아이들이 자라는 자리'),'school':('세움기독학교 교실','Learn. Love. Grow.','배우고 사랑하며 자랍니다'),
'pathway':('길을 함께 걷는 두 사람','One step at a time','한 걸음씩 함께합니다'),'courses':('강단에 펼친 성경','Learn it. Live it.','배운 대로 살아 봅니다','bible'),'first-steps':('1층 카페 마노아','Come and ask','편하게 물어 보세요','cafe'),'baptism':('고요한 물결','A new beginning','새로운 시작입니다'),'community':('집 앞에 둘러앉아 함께 먹고 웃는 목장 식구들','Around one table','한 식탁에 둘러앉은 가족'),
'compassion':('음식을 나누어 담는 봉사자들의 손','Love in action','사랑은 움직입니다'),'missions':('노을 아래 끝없이 이어진 산','Go into all the world','온 천하에 다니며'),'culture':('불 켜진 창 너머로 이야기하는 사람들','More than Sundays','주일 밖에서도 만납니다')}
TOP={'serve':'마당에서 찬양으로 섬기는 성도들','events':'아침 햇살이 드는 골목','music':'함께 어울려 움직이는 사람들'}
LOW=('community','kids','infants','elementary','compassion'); SPLIT=('pastor','teachings'); BLK=('staff','vision')
def S(en,ko,body,c=''): return f'<section class="s {c}"><div class="w">{T(en,ko)}{body}</div></section>'
def S2(en,ko,body,c=''): return f'<section class="s {c}"><div class="w two2">{T(en,ko)}<div>{body}</div></div></section>'
tx=lambda *p:'<div class="txt">'+''.join(f'<p>{x}</p>' for x in p)+'</div>'
def rows(l,c=''): return f'<ul class="t {c}">'+''.join('<li>'+f'<b>{r[0]}</b>'+(f'<em>{r[1]}</em>' if len(r)>2 else '')+f'<span>{r[-1]}</span></li>' for r in l)+'</ul>'
def acc(l): return '<div class="ac">'+''.join(f'<details><summary>{q}</summary><div class="a">'+''.join(f'<p>{x}</p>' for x in ([a] if isinstance(a,str) else a))+'</div></details>' for q,a in l)+'</div>'
def steps(l): return '<ol class="st">'+''.join(f'<li><div><h3>{a}</h3><p>{b}</p></div></li>' for a,b in l)+'</ol>'
def grid(l):
    o=''
    for s,en,ko,d,*i in l: o+=f'<a href="@/{s}/"{"" if i else " class=bare"}>'+(pic(*i[0]) if i else '')+f'<h3><b lang="en">{en}</b>{ko}</h3><p>{d}</p></a>'
    return f'<div class="gd">{o}</div>'
ul=lambda l:'<ul class="ls">'+''.join(f'<li>{x}</li>' for x in l)+'</ul>'
A=lambda u,t,c='':f'<a class="btn {c}" href="{u}"'+(' target="_blank" rel="noopener"' if u.startswith('http') else '')+f'>{t}</a>'
btns=lambda *b:'<div class="btns">'+''.join(b)+'</div>'
CALL=A('tel:'+TEL,'전화로 문의하기')
def dt(t):
    m=re.match(r'(\d+)년\s*(\d+)월\s*(\d+)일\s*세움교회\s*(\S+)',t); return f'{m[1]}년 {int(m[2])}월 {int(m[3])}일 '+{'예배':'주일예배','성탄예배':'성탄예배','수요예배':'수요기도회'}.get(m[4],m[4])
def vids(l): return '<div class="vd">'+''.join(f'<button type="button" class="v" data-v="{v}"><i><img src="https://i.ytimg.com/vi/{v}/mqdefault.jpg" alt="" loading="lazy" width="320" height="180"></i><span>{html.escape(t)}</span></button>' for v,t in l)+'</div>'
def big(v,img,t): return f'<button type="button" class="v big" data-v="{v}"><i><img src="{img}" alt="" loading="lazy"></i><span>{t}</span></button>'
def page(slug,title,desc,*body):
    body=list(body); h=body[0]
    if isinstance(h,HH):
        if slug in SPLIT: body[0]=h.two
        elif slug in TOP: body[0]=FB(slug,TOP[slug],re.sub(r'class="btn ?"','class="btn l"',h.x),'top')
        elif slug in BLK: body[0]=h.replace('class="h0"','class="h0 blk"')
        elif slug in PH: a,en,ko,*n=PH[slug]; body[0]=h+FB(n[0] if n else slug,a,T(en,ko),'r low' if slug in LOW else 'r')
        elif slug=='about': body[0]=h+FB('about','본당에 모인 세움교회 성도들',T('A family on mission','다음 세대를 세우고 세상을 변화시키는 선교적 교회'),'low')
    P[slug]=(title,desc,''.join(body))
SUN=[(v,dt(t)) for v,t in V['sun']]; WED=[(v,dt(t)) for v,t in V['wed']]
SPC=[(v,f'{8-k}. 하나님이 찾으시는 충성된 사람, 김미진 간사') for k,v in enumerate('szfFlZMmsdg t_vXhzKY3vs zP1B-RERgtY awMqiQCNi54 mby5xZ9LWvA 7qu1e2YuFUc rRUaGhp7oSQ UB1wq24gOH4'.split())]
CHO=[(a,b) for a,b in zip('QUo1r1PhJcs aHQ8O9JcPfw GfEcIezUFl0 46OJDE7VoEc kt_9-xVpPuc S1PfGTXeZ_Y MyOKV8JXyTo DMUAwOJD7vQ gpgmTfM54PY meGAywhCV2o RwFehd3p0yY vdakT0J4LX0'.split(),['이 눈에 아무 증거 아니 뵈어도','주의 크신 사랑의 힘으로','존귀한 주, 우리 왕!','저 밝고 빛난 천국에','주 예수 내 삶을 변화시키네','믿음은','물가로 나오라','사랑','황무지가 장미꽃 같이','누가 우리를','예수 십자가에 흘린 피로써','예수 사랑하심을'])]
PRA=[('06C7etDcHfg','2024년 9월 찬양 기도회'),('n_SQ9oMUzZo','2024년 8월 찬양 기도회')]
CARD='''<form class="fm" data-mail="%s"><label>이름<input name="이름" autocomplete="name" required></label><label>연락처<input name="연락처" autocomplete="tel" inputmode="tel"></label><label>%s<textarea name="내용" required></textarea></label><div class="btns" style="margin-top:4px"><button class="btn">이메일로 보내기</button><a class="btn l" href="tel:031-865-0091">전화로 문의하기</a></div><small>보내기를 누르면 쓰시는 이메일 창이 열립니다. 이 홈페이지에는 적으신 내용이 남지 않습니다.</small></form>'''
# --- 교회소개
page('about','비전과 핵심 가치','세움교회가 무엇을 믿고 어떤 교회로 세워지고 있는지 소개합니다.',
 H('Love God. Build people.','하나님을 사랑하고, 사람을 세우는 교회','세움교회는 하나님 사랑과 이웃 사랑을 실천하며 성령충만한 공동체를 사모합니다. 하나님과 친밀하게 사귀며 영혼을 구원하고, 다음 세대를 세우고, 세상을 변화시키는 선교적 교회를 지향합니다.',('house','파란 하늘 아래 세움교회 건물')),
 S('What we value','핵심 가치 다섯 가지','<ul class="vl">'+''.join(f'<li>{pic(n,a)}<h3><b lang="en">{en}</b>{ko}</h3><p>{d}</p></li>' for n,a,en,ko,d in [
 ('bible','강단에 펼친 성경','The Word','말씀','하나님을 사랑합니다. 온 교회가 일 년에 성경을 한 번 읽습니다.'),
 ('vow','성도들 앞에서 믿음을 서약하는 청년들','Souls','영혼 구원','한 영혼을 구원하고 그리스도의 제자로 세웁니다.'),
 ('community','집 앞에 둘러앉아 웃는 목장 식구들','Family','가족','목장이 영적인 가족이 되어 서로 사랑하고 돌봅니다.'),
 ('kids','선생님 말씀을 듣는 아이들','Next Generation','다음 세대','가정과 학교와 교회가 하나 되어 아이들을 키웁니다.'),
 ('compassion','음식을 나누어 담는 봉사자들의 손','Neighbors','이웃 섬김','이웃과 다른 교회를 사랑으로 섬깁니다.')])+'</ul>','soft'),
 S2('Who we are','우리는 이런 공동체입니다',tx('세움교회는 2012년 이진행 목사가 개척한 대한예수교장로회(통합) 교회입니다. 경기도 양주시 덕계동에 있습니다.')+ul(['말씀 위에 온전히 세워져 가는 말씀 공동체','영과 진리로 예배하는 예배 공동체','하나님 나라를 복음으로 세워 가는 제자 공동체','서로 사랑하며 회복하는 가족 공동체','다음 세대에게 신앙을 물려주는 키움 공동체'])+btns(A('@/vision/','비전 선언문 읽기'),A('@/staff/','섬기는 분들','l'))))
page('vision','비전 선언문','세움교회 사명 선언문과 목회 실천 사항입니다.',
 H('Our Vision','비전 선언문','세움교회의 사명 선언문과 다섯 공동체의 모습입니다.'),
 S2('Mission','사명 선언문',tx('세움교회는 삼위의 하나님, 성부 성자 성령 하나님을 믿고 고백하면서 그리스도 안에서 말씀의 반석 위에 말씀 공동체로 온전히 세워져 가고, 잃어버린 영혼을 그리스도께 인도하여 세상을 치유하고 변혁시켜 하나님 나라를 복음으로 세워 가는 그리스도의 제자 공동체입니다.','또한 하나님을 기쁘시게 하고 세상에 감동을 주며 영과 진리로 예배하는 예배 공동체이며, 가정이 회복되고 변혁되며 서로 사랑하는 진실한 가족 공동체로, 다음 세대에게 신앙을 계승하여 복음의 능력을 드러내는 키움 공동체입니다.','우리의 비전은 하나님과 친밀한 교제를 통하여 영혼 구원에 앞장서고, 다음 세대를 세워 가며, 세상을 변화시키는 선교적 교회입니다.'),'soft'),
 S('How we live it','목회 실천 사항',acc([('말씀 공동체','온 교회가 일 년에 성경을 한 번 읽고, 기도로 삼위일체 하나님과 더 깊이 사귀며 말씀을 묵상합니다. 목장을 중심으로 말씀과 기도로 믿음이 자라도록 힘씁니다.'),('제자 공동체','한 영혼을 구원하는 일이 교회가 있는 까닭임을 알고, 그리스도의 제자로 배우고 가르칩니다. 지상명령을 이루는 일에 적극적으로 참여합니다.'),('가족 공동체','각 목장이 영적인 가족이 되어 교회를 이룹니다. 가정을 회복시키며 서로 사랑하고 치유하는 진실한 가족을 지향합니다.'),('예배 공동체','부르시는 곳 어디서든 예배자로 살아갑니다. 이웃을 사랑하고 섬기는 일로 하나님을 경배합니다.'),('키움 공동체','신앙을 물려주는 일을 하나님이 기뻐하심을 알고, 가정과 학교와 교회가 하나 되어 다음 세대를 하나님 나라의 대사로 키웁니다.')])))
page('pastor','담임목사','세움교회 이진행 담임목사를 소개합니다.',
 H('Meet our pastor','이진행 담임목사','말씀이 중심이 되어 영혼 구원에 앞장서고, 한 가족이 되어 다음 세대를 하나님 나라의 대사로 세워 가는 교회를 꿈꿉니다.',('teach','강단에서 말씀을 전하는 담임목사')),
 S2('Ministry','목회와 섬김',ul(['세움교회 개척, 현 담임목사 (2012년)','총회 파송 선교사 (칠레)','샘물교회, 강북제일교회 부목사','천성교회, 서소문교회 교육전도사','세움기독학교 이사장','NGO 우리(르완다) 이사','RZM(터키 난민 선교) 선교 이사']),'soft'),
 S2('Study','공부한 길',ul(['한국외국어대학교 스페인어과 졸업','장로회신학대학교 신학대학원 졸업','장로회신학대학원 일반대학원 신학과 졸업(Th.M.)','풀러신학교 목회학박사 과정(D.Min.)','서울사이버대학교 사회복지학과 졸업'])+btns(A('@/sunday/','주일예배 말씀 보기'))))
page('staff','섬기는 분들','세움교회 교역자와 장로를 소개합니다.',
 H('Our Team','섬기는 분들','세움교회를 섬기는 교역자와 장로입니다.'),
 S('Pastors & Staff','교역자',rows([('이진행 목사','담임목사'),('이갑헌 목사','협력목사, 세움 선교원'),('이기창 목사','교육목사, 교육부 총괄, 중고등부, 청년부'),('권혁돈 전도사','교회 행정, 선교원, HBC 야구교실'),('권선영 전도사','선교원, 아동부'),('권지영 전도사','선교원, 유아부'),('배에스더 전도사','영어 예배')],'n2'),'soft'),
 S('Elders','장로',rows([('조영철 장로','제1사역'),('정재교 장로','제2사역')],'n2')+btns(A('@/pastor/','담임목사 소개'),A('@/serve/','섬김의 자리','l'))))
page('visit','오시는 길','경기도 양주시 고덕로 139번길 36-6. 지도, 주차, 전화 안내입니다.',
 H('Find us','오시는 길',f'{ADDR} (덕계동)<br>전화 {TEL}',('entrance','세움교회 현관 유리문'),A(NV,'네이버 지도')+A(KK,'카카오맵','l')+f'<button type="button" class="btn l" data-copy="{ADDR}">주소 복사</button>'),
 f'<section class="s soft"><div class="w"><iframe class="map" src="{GM}" title="세움교회 지도" loading="lazy"></iframe></div></section>',
 S2('Parking','주차 안내',tx('본당 현관 앞에 새가족 전용 주차장이 있습니다. 교회에 도착해 비상등을 켜 주시면 주차위원이 안내해 드립니다.','현관으로 들어오시면 엘리베이터와 계단이 있습니다. 본당은 4층입니다.')+btns(A('@/welcome/','처음 오셨나요?'),A('@/tour/','미리 둘러보기','l'))))
page('faq','자주 묻는 질문','주차, 등록, 세례, 아이 예배 등 자주 묻는 질문에 답합니다.',
 H('Questions?','자주 묻는 질문','찾으시는 답이 없으면 언제든 전화해 주세요.','',CALL),
 S('Sundays','주일',acc([('몇 시에 가면 되나요?','주일예배는 오전 9시와 11시, 4층 본당에서 드립니다. <a href="@/gather/">주일예배 안내</a>'),('차를 가져가도 되나요?','네. 본당 현관 앞에 새가족 전용 주차장이 있습니다. 비상등을 켜 주시면 주차위원이 안내해 드립니다.'),('아이와 함께 가도 되나요?','네. 영아부부터 청소년부까지 나이에 맞는 예배가 있습니다. 4층에는 본당이 내려다보이는 자모실도 있습니다. <a href="@/kids/">다음세대 안내</a>'),('집에서 예배를 볼 수 있나요?',f'네. 유튜브에서 예배 실황과 지난 영상을 보실 수 있습니다. <a href="@/teachings/">말씀 보기</a>')]),'soft'),
 S('Becoming family','등록과 세례',acc([('교회에 등록하려면 어떻게 하나요?','주일에 4층 본당 뒤편 새가족팀을 찾아 주세요. 3주 바나바 교육을 마치면 등록 교인이 됩니다. <a href="@/welcome/">새가족 안내</a>'),('세례는 언제 받을 수 있나요?','세례식은 상시로 있습니다. 말씀해 주시면 세례교육을 받고 세례를 받으실 수 있습니다. 초등학생부터 가능합니다. <a href="@/baptism/">세례 안내</a>'),('목장이 무엇인가요?','함께 삶을 나누고 기도하는 작은 모임입니다. 새가족 교육을 마치면 목장에 속하게 됩니다. <a href="@/community/">목장 안내</a>'),('다른 교회에 다니는데 삶 공부를 들을 수 있나요?','첫 과정인 생명의 삶은 다른 교회 성도님도 신청하실 수 있습니다. <a href="@/courses/">삶 공부 안내</a>')])))
page('access','편의 안내','엘리베이터, 자모실, 주차 등 편하게 오시도록 돕는 안내입니다.',
 H('Made easy','편의 안내','도움이 필요하시면 오시기 전에 전화해 주세요.',('lobby','4층 본당 앞 로비'),CALL),
 S('Getting around','건물 안에서',rows([('엘리베이터','현관에서 4층 본당까지 이어집니다.'),('주차','본당 현관 앞에 새가족 전용 주차장이 있습니다.'),('자모실','4층에서 본당을 내려다보며 아이와 함께 예배합니다. 로비에서 계단을 조금 올라갑니다.'),('실시간 예배','오시기 어려운 날에는 유튜브로 함께하실 수 있습니다.')],'n2')+btns(A('@/tour/','교회 둘러보기'),A('@/visit/','오시는 길','l')),'soft'))
# --- 예배
page('welcome','처음 오셨나요?','세움교회에 처음 오시는 분을 위한 안내입니다.',
 H('New to Seum?','처음 오신 여러분을 환영합니다','교회에 나오시기까지 걱정과 고민이 있으셨을 것입니다. 세움교회에서 하나님 안의 참된 기쁨을 맛보시기 바랍니다.',('wave','손을 흔들며 맞이하는 성도들'),A('#card','방문 인사 남기기')+A('@/visit/','오시는 길','l')),
 S('Your first Sunday','처음 오시는 날',steps([('주차','현관 앞 새가족 전용 주차장으로 오셔서 비상등을 켜 주세요. 주차위원이 안내해 드립니다.'),('4층 본당으로','엘리베이터를 타고 4층으로 올라오세요. 주일예배는 오전 9시와 11시입니다.'),('아이는 부서로','나이에 맞는 예배로 안내해 드립니다. <a href="@/kids/">다음세대 안내</a>'),('새가족팀과 인사','4층 본당 뒤편에 새가족팀이 있습니다. 궁금한 것을 편하게 물어 보세요.')])+btns(A('@/#visit','우리 가족 동선 만들기','l')),'soft'),
 S2('Becoming family','등록 안내',tx('새가족마다 바나바가 함께합니다. 바나바는 새가족이 교회에 편히 자리 잡도록 돕는 섬김이입니다.','3주 바나바 교육 \'행복한 만남\'을 마치면 등록 교인이 되고 목장에 속하게 됩니다.')+rows([('첫째 주','새가족과의 만남'),('둘째 주','목사님과의 만남'),('셋째 주','교회와의 만남')],'n2')+tx('교육은 주일 오전 10시부터 10시 50분까지입니다. 시간이 안 되시면 식사 뒤 오후 1시 10분부터 2시까지 들으실 수 있습니다.')),
 f'<section class="s soft" id="card"><div class="w">{T("Say hello","방문 인사 남기기")}{CARD%("세움교회 방문 인사","전하고 싶은 말씀, 궁금한 점")}</div></section>')
page('gather','주일예배','주일예배와 부서 예배 시간, 장소 안내입니다.',
 H('Gather on Sundays','주일예배','주일예배는 온 교회가 함께 모이는 자리입니다. 찬양하고, 말씀을 듣고, 서로를 위해 기도합니다. 누구든 환영합니다.',('sanctuary','4층 본당에서 예배하는 성도들'),A('@/visit/','오시는 길')+A(YT+'/live','실시간 예배','l')),
 S('Sundays','주일',rows([('주일 1부 예배','오전 9:00','4층 본당'),('주일 2부 예배','오전 11:00','4층 본당'),('<a href="@/infants/">영아부</a>','오전 10:30','2층 영아부실'),('<a href="@/preschool/">유치부</a>','오전 11:00','1층 선교원'),('<a href="@/elementary/">아동부</a>','오전 11:00','2층 강당'),('<a href="@/youth/">청소년부</a>','오전 11:00','3층'),('<a href="@/youngadults/">청년대학부</a>','오후 1:20','2층 예배실'),('찬양 예배','오후 2:00','매달 마지막 주일, 4층 본당')]),'soft'),
 S('Through the week','평일',rows([('새벽기도','오전 5:30','평일, 4층 본당'),('수요기도회','오후 7:20','수요일, 4층 본당'),('금요기도회','오후 9:00','금요일, 4층 본당. 자율 개인 찬양예배')])+btns(A('@/prayer/','기도회 안내','l'))),
 S('Coming up','다가오는 모임','<ul class="nx" data-next="6"></ul>','soft'))
page('prayer','기도회','새벽기도, 수요기도회, 금요기도회, 하가다 기도회 안내입니다.',
 H('Pray with us','함께 기도합니다','새벽부터 밤까지 기도의 자리가 열려 있습니다. 누구나 오실 수 있습니다.',('bible','강단에 펼친 성경')),
 S('Weekly rhythm','한 주의 기도',rows([('새벽기도','오전 5:30','평일, 4층 본당. 자유기도와 큐티'),('수요기도회','오후 7:20','수요일, 4층 본당'),('목요 하가다 기도회','오후 8:00','목요일, 3층 비전소강당'),('금요기도회','오후 9:00','금요일, 4층 본당. 자율 개인 찬양예배')])+btns(A('@/news-haggadah/','하가다 기도회 소식','l'),A('@/wednesday/','수요기도회 영상','l')),'soft'),
 f'<section class="s" id="ask"><div class="w">{T("How can we pray?","기도를 부탁해 주세요")}{tx("중보기도팀이 함께 기도합니다. 기도가 필요하신 일을 적어 주세요.")}{CARD%("세움교회 기도 부탁","기도 제목")}</div></section>')
page('music','찬양','예배찬양팀과 임마누엘찬양대를 소개합니다.',
 H('Sing together','찬양','예배찬양팀과 임마누엘찬양대가 예배를 섬깁니다.',('sing','마당에서 찬양하는 성도들')),
 S('Immanuel Choir','임마누엘찬양대가 부른 중앙성가 40집',vids(CHO),'soft'),
 S('Praise nights','찬양 기도회',vids(PRA)+btns(A('@/serve/','찬양으로 섬기기','l'))))
page('give','드림','감사로 드리는 헌금 안내입니다.',
 FB('give1','건물 사이로 올려다본 파란 하늘',T('Give','드림','h1')+'<p>받은 은혜에 감사하며 기쁨으로 헌금을 드립니다.</p>'+btns(A('#how','헌금 드리기','l')),'top'),
 '<section class="s" id="how"><div class="w gv"><div>'+T('Give in worship','예배 때 드리기')+tx('예배에 오셔서 4층 본당 헌금대에 드리실 수 있습니다.')+btns(A('@/gather/','예배 시간 보기','l'))+'</div><div>'+T('Give online','계좌로 드리기')+tx('계좌로 드리고 싶으시면 교회로 전화해 주세요. 계좌번호를 안내해 드립니다.')+btns(A('tel:'+TEL,'계좌 문의 '+TEL,'l'))+'</div></div></section>',
 FB('give2','위에서 내려다본 도시의 거리',T('Love our neighbors','이웃과 선교지를 함께 섬깁니다')+btns(A('@/compassion/','이웃 섬김','l'),A('@/missions/','해외선교','l')),'r'),
 FB('give3','노을이 물든 길과 가로등',T('A cheerful giver','기쁨으로 드리는 마음')+'<p>각각 그 마음에 정한 대로 할 것이요 인색함으로나 억지로 하지 말지니 하나님은 즐겨 내는 자를 사랑하시느니라<br><small>고린도후서 9장 7절, 개역개정</small></p>','r'))
# --- 말씀
THUMB=lambda v:f'https://i.ytimg.com/vi/{v}/hqdefault.jpg'
page('teachings','말씀','주일예배, 수요기도회, 특별예배 말씀 영상입니다.',
 H('Teachings','말씀','지난 예배의 말씀을 다시 보고 들으실 수 있습니다. 가장 새로운 예배가 맨 먼저 나옵니다.',('bible','강단에 펼친 성경'),A(YT+'/live','실시간 예배')+A(YT+'?sub_confirmation=1','유튜브 구독','l')),
 S('Latest','가장 최근 주일예배',big(L_SUN,'@/assets/img/p/teach.webp?v=1','누르면 가장 최근 예배가 나옵니다'),'dark'),
 S('Series','모아 보기',grid([('sunday','Sundays','주일예배 말씀','매주 주일예배 실황입니다.'),('wednesday','Wednesdays','수요기도회 말씀','매주 수요기도회 실황입니다.'),('special','Faithful','특별예배','하나님이 찾으시는 충성된 사람, 김미진 간사. 여덟 편입니다.'),('praise','Praise nights','찬양 기도회','함께 찬양하고 기도한 밤입니다.'),('music','Choir','임마누엘찬양대','찬양대가 부른 성가 열두 곡입니다.')])))
page('sunday','주일예배 말씀','세움교회 주일예배 실황 영상입니다.',H('Sundays','주일예배 말씀','누르면 그 자리에서 바로 나옵니다.'),
 S('Latest','가장 최근 예배',big(L_SUN,'@/assets/img/p/teach.webp?v=1','누르면 가장 최근 예배가 나옵니다'),'dark'),S('Past Sundays','지난 예배',vids(SUN[:9])+btns(A('https://www.youtube.com/playlist?list='+L_SUN,'유튜브에서 모두 보기','l'))))
page('wednesday','수요기도회 말씀','세움교회 수요기도회 실황 영상입니다.',H('Wednesdays','수요기도회 말씀','매주 수요일 오후 7시 20분, 4층 본당에서 모입니다.'),
 S('Latest','가장 최근 기도회',big(L_WED,'@/assets/img/p/bible.webp?v=1','누르면 가장 최근 영상이 나옵니다'),'dark'),S('Past Wednesdays','지난 기도회',vids(WED[:9])+btns(A('https://www.youtube.com/playlist?list='+L_WED,'유튜브에서 모두 보기','l'))))
page('special','특별예배','하나님이 찾으시는 충성된 사람, 김미진 간사 특별예배 영상입니다.',H('Faithful','하나님이 찾으시는 충성된 사람','김미진 간사와 함께한 특별예배입니다. 모두 여덟 편입니다.'),S('Eight messages','첫 편부터 차례로',vids(SPC[::-1])+btns(A('https://www.youtube.com/playlist?list=PLEM0xf_nMwepJq9jNm6EUCXU9zkMOuutx','특별저녁기도회 영상','l'),A('https://www.youtube.com/playlist?list=PLEM0xf_nMwepznB-I1yojSV0KH2ec63f9','특별새벽기도회 영상','l')),'soft'))
page('praise','찬양 기도회','세움교회 찬양 기도회 영상입니다.',H('Praise nights','찬양 기도회','매달 마지막 주일 오후 2시, 4층 본당에서 찬양 예배로 모입니다.'),S('Watch','지난 찬양 기도회',vids(PRA)+btns(A('@/music/','찬양 소개','l')),'soft'))
# --- 다음세대
page('kids','다음세대','영아부부터 청년까지 나이에 맞는 예배 안내입니다.',
 H('Next Generation','다음세대','가정과 학교와 교회가 하나 되어 아이들을 믿음으로 키웁니다.',('kinder','1층 선교원 교실')),
 S('Find your place','나이에 맞는 예배',rows([('<a href="@/infants/">영아부</a>','오전 10:30','만 0~3세, 2층 영아부실'),('<a href="@/preschool/">유치부</a>','오전 11:00','1층 선교원'),('<a href="@/elementary/">아동부</a>','오전 11:00','2층 강당'),('<a href="@/youth/">청소년부 ‘하다’</a>','오전 11:00','3층'),('<a href="@/youngadults/">청년대학부</a>','오후 1:20','2층 예배실')])+tx('아기와 함께 본당 예배를 드리고 싶으시면 4층 자모실을 이용해 주세요. 큰 유리창으로 본당이 내려다보입니다.'),'soft'),
 S('More for families','가정을 위해',grid([('family','Family','가정과 함께','유아세례와 가족이 함께 드리는 예배입니다.'),('childcare','Childcare','세움 선교원','1층에 있는 선교원입니다.',('childcare','선교원 교실')),('school','Seum School','세움기독학교','신앙으로 배우는 기독 대안학교입니다.',('school','세움기독학교 교실'))])))
page('infants','영아부','만 0~3세 아기와 부모가 함께 드리는 예배입니다.',
 H('Infants','영아부','만 0~3세 아기들이 하나님께 생애 첫 예배를 드립니다. 부모와 교사가 함께 아이를 믿음으로 키웁니다.','',CALL),
 S('When & where','모이는 때',rows([('영아부 예배','오전 10:30','주일, 2층 영아부실')])+tx('예배, 말씀놀이, 함께 먹기, 자유놀이 순서로 이어집니다. 오전 10시부터 오셔서 아이가 자리에 익숙해지도록 도와주세요.'),'soft'),
 S2('What we hope','이렇게 자라도록 돕습니다',ul(['성품을 배웁니다.','즐거움과 경건함을 배웁니다.','가정이 힘을 모아 아이의 영적 성장을 돕습니다.'])+'<p class="q">예수는 지혜와 키가 자라가며 하나님과 사람에게 더욱 사랑스러워 가시더라<cite>누가복음 2장 52절, 개역개정</cite></p>'))
page('preschool','유치부','세움교회 유치부 예배 안내입니다.',
 H('Preschool','유치부','하나님이 원하시는 뜻대로 순종하며 거룩하게 구별되는 어린이로 자랍니다.',('kinder','유치부가 모이는 1층 선교원'),CALL),
 S('When & where','모이는 때',rows([('유치부 예배','오전 11:00','주일, 1층 선교원'),('담당','권지영 전도사')] if 0 else [('유치부 예배','오전 11:00','주일, 1층 선교원')])+tx('담당 교역자는 권지영 전도사입니다.'),'soft'),
 S2('What we hope','교육 목표',tx('하나님의 선하시고 기뻐하시고 온전하신 뜻을 말씀으로 깨닫고, 믿음으로 따라가는 어린이가 됩니다.','주제 말씀은 로마서 12장 2절입니다.')))
page('elementary','아동부','세움교회 아동부 예배 안내입니다.',
 H('Elementary','아동부','말씀과 기도 안에서 성령의 열매를 가득 맺는 어린이로 자랍니다.',('hall','아동부가 모이는 2층 강당'),CALL),
 S('When & where','모이는 때',rows([('아동부 예배','오전 11:00','주일, 2층 강당')])+tx('담당 교역자는 권선영 전도사입니다.'),'soft'),
 S2('What we do','함께하는 일',tx('올해의 주제 말씀은 갈라디아서 5장 22~23절, 성령의 열매입니다.' if 0 else '주제 말씀은 갈라디아서 5장 22~23절, 성령의 열매입니다.','말씀 암송 프로젝트를 밴드에서 함께하고 있습니다.')+btns(A('https://band.us/n/a8a20f31n2W8Q','말씀 암송 밴드'))))
page('youth','청소년부 ‘하다’','세움교회 청소년부 ‘하다’를 소개합니다.',
 H('HADA','청소년부 ‘하다’','세상을 움직이고 하나님 나라를 세우는 청소년 공동체입니다.',('youth','청소년부가 모이는 3층'),CALL),
 S('When & where','모이는 때',rows([('청소년부 예배','오전 11:00','주일, 3층')])+tx('담당 교역자는 이기창 목사입니다.'),'soft'),
 S2('Why HADA?','‘하다’라는 이름',ul(['하나님과 다음세대의 첫 글자를 땄습니다.','예수님을 믿는 믿음 안에서 무엇이든 다 하다! (빌립보서 4장 13절)','주 안에서 항상 기뻐하다!','세상을 움직이고 하나님 나라를 세우는 세움하다!'])))
page('youngadults','청년대학부','세움교회 청년대학부 예배 안내입니다.',
 H('Young Adults','청년대학부','청년과 대학생이 함께 예배하고 삶을 나눕니다.',('lawn','마당에 둘러앉아 예배하는 성도들'),CALL),
 S('When & where','모이는 때',rows([('청년대학부 예배','오후 1:20','주일, 2층 예배실')])+tx('담당 교역자는 이기창 목사입니다. 처음 오시면 편하게 전화해 주세요.'),'soft'))
page('family','가정과 함께','유아세례와 가족이 함께하는 신앙 안내입니다.',
 H('Faith at home','가정과 함께','부모가 교사가 되고, 가정과 학교와 교회가 하나 되어 아이들에게 신앙을 물려줍니다.',('dining','함께 식사하는 3층 식당'),A('@/#visit','우리 가족 동선 만들기')),
 S2('Infant baptism','유아세례',rows([('받는 나이','만 2세(24개월) 미만'),('부모','한 분 이상이 세례교인'),('때','한 해 세 번. 어린이주일, 추수감사절, 성탄절')],'n2')+btns(A('@/baptism/','세례 안내','l')),'soft'),
 S('Together','온 가족이 함께',grid([('kids','Next Gen','나이에 맞는 예배','영아부터 청년까지 예배 시간과 장소입니다.'),('news-haggadah','Haggadah','목요 하가다 기도회','초등 고학년부터 어른까지 함께 모입니다.'),('courses','Marriage & Parents','부부의 삶, 부모의 삶','가정을 세우는 삶 공부입니다.')])))
page('childcare','세움 선교원','세움교회 1층 세움 선교원 안내입니다.',
 H('Seum Childcare','세움 선교원','교회 1층에 있습니다. 모집 안내와 하루 이야기는 선교원 블로그에서 보실 수 있습니다.',('kinder','세움 선교원 교실'),A('https://blog.naver.com/seum-children','선교원 블로그')+A('tel:'+TEL,'전화로 문의하기','l')))
page('school','세움기독학교','신앙으로 배우는 세움기독학교 안내입니다.',
 H('Seum Christian School','세움기독학교','가정과 교회와 학교가 함께 아이를 키웁니다. 학교생활은 학교 블로그에서 보실 수 있습니다. 입학은 전화로 문의해 주세요.',('school','세움기독학교 복도'),A('https://blog.naver.com/seumschool2022','학교 블로그')+A('tel:'+TEL,'전화로 문의하기','l')),
 S('See the school','학예발표회',vids([('qQ8ZGZfh2A4','Blessing Day, 세움기독학교 학예발표회')]).replace('"vd"','"vd one"')+btns(A('@/news-sijo/','학생시조백일장 수상 소식','l')),'soft'))
# --- 양육
page('pathway','신앙의 길','처음 오신 날부터 섬기는 자리까지 함께 걷는 길입니다.',
 H('The Pathway','신앙의 길','혼자 걷지 않습니다. 처음 오신 날부터 섬기는 자리까지 한 걸음씩 함께합니다.',('bible','강단에 펼친 성경')),
 S('Step by step','한 걸음씩',steps([('주일예배','먼저 와서 함께 예배합니다. <a href="@/gather/">주일예배 안내</a>'),('바나바 교육, 3주','교회를 알아 가고 등록 교인이 됩니다. <a href="@/welcome/">새가족 안내</a>'),('세례','예수님을 믿는 믿음을 고백합니다. <a href="@/baptism/">세례 안내</a>'),('목장','작은 가족 안에서 삶을 나눕니다. <a href="@/community/">목장 안내</a>'),('생명의 삶, 13주','담임목사와 함께 성경과 믿음의 기초를 배웁니다. <a href="@/courses/">삶 공부 안내</a>'),('섬김','생명의 삶을 마치면 교회 사역을 시작할 수 있습니다. <a href="@/serve/">섬김의 자리</a>')]),'soft'),
 S2('Not sure yet?','아직 잘 모르겠다면',tx('믿음이 처음이시거나 궁금한 것이 많으시면 여기서 시작해 보세요.')+btns(A('@/first-steps/','믿음이 궁금하신 분'),A('@/faq/','자주 묻는 질문','l'))))
C=[('생명의 삶 (13주)','가장 기본이 되는 삶 공부입니다. 담임목사가 인도합니다. 성경의 기초를 이해하고 구원의 확신을 얻도록 돕습니다. 교회 사역은 이 과정을 마친 뒤 시작할 수 있습니다. 처음 오신 분, 이사 오신 분, 다른 교회 성도님도 신청하실 수 있습니다.'),('새로운 삶 (12주)','생명의 삶을 마친 세움 교인이 듣습니다. 가치관이 바뀌고 올바른 선택을 하며 하나님 나라를 이루어 가는 길을 배웁니다. 목장을 바르게 이해하는 데도 도움이 됩니다.'),('경건의 삶','날마다 하나님과 친밀하게 사귀며 신앙을 실천하고 돌아보도록 돕습니다.'),('하나님을 경험하는 삶','필수 과정입니다. 여는 때는 교회로 문의해 주세요.')]
C2=[('생명 언어의 삶','우리가 쓰는 말을 돌아봅니다. 잘못된 말버릇을 바꾸고 생명을 주는 말을 연습합니다.'),('확신의 삶','십자가와 부활의 복음을 이해하고, 하나님 자녀의 신분을 누리는 신앙의 기초를 놓습니다.'),('기쁨의 삶','교회가 무엇인지 이해하고 하나님의 풍성함을 누리고 나눕니다.'),('은혜의 삶','하나님의 조건 없는 사랑 안에서 참 자아를 회복합니다.'),('회복의 삶','마음 깊은 곳이 치유되고 진정한 자유를 경험합니다.'),('체험의 삶','성령을 바르게 이해하고 성령 충만하게 살아갑니다.'),('균형의 삶','지도자로서 균형 있고 조화로운 신앙생활을 하도록 돕습니다.'),('부부의 삶','부부가 그리스도 안에서 풍성한 사랑을 누리도록 돕습니다.'),('부모의 삶','자녀를 그리스도의 사랑으로 키우도록 돕습니다.'),('제자의 삶','그리스도의 제자로 살아가도록 돕습니다.')]
page('courses','삶 공부','생명의 삶, 새로운 삶 등 세움교회 삶 공부 안내입니다.',
 H('Life Courses','삶 공부','배운 대로 살아 보는 공부입니다. 필수 과정 네 가지를 마친 뒤 필요한 과정을 골라 들으실 수 있습니다.',('bible','강단에 펼친 성경'),CALL),S('Core courses','필수 삶 공부',acc(C),'soft'),S('Choose a course','선택 삶 공부',acc(C2)+btns(A('@/pathway/','신앙의 길 보기','l'))))
page('first-steps','믿음이 궁금하신 분','믿음이 처음이신 분을 위한 안내입니다.',
 H('Start here','믿음이 궁금하신 분','교회가 처음이어도, 믿지 않으셔도 괜찮습니다. 궁금한 것을 편하게 물어 보세요.',('cafe','1층 카페 마노아'),A('#ask','질문 남기기')),
 S2('A happy life','행복한 삶',tx('믿지 않는 분들을 위한 삶 공부입니다. 마음이 치유되며 하나님의 사랑을 느끼도록 돕습니다.','여는 때와 신청 방법은 전화로 안내해 드립니다.')+btns(CALL,A('@/faq/','자주 묻는 질문','l')),'soft'),
 f'<section class="s" id="ask"><div class="w">{T("Ask us","질문 남기기")}{CARD%("세움교회에 묻습니다","궁금한 점")}</div></section>')
page('baptism','세례','세례, 입교, 유아세례 안내입니다.',
 H('Baptism','세례','예수님을 믿는 믿음을 고백하고 하나님의 자녀로 새롭게 사는 시작입니다.','',CALL),
 S2('Baptism','세례와 입교',tx('세례식은 상시로 있습니다. 언제든지 말씀하시면 영접과 세례교육을 받고 세례를 받게 됩니다.')+rows([('받는 나이','초등학생부터'),('입교','유아세례를 받으신 분')],'n2'),'soft'),
 S2('Infant baptism','유아세례',rows([('받는 나이','만 2세(24개월) 미만'),('부모','한 분 이상이 세례교인'),('때','한 해 세 번. 어린이주일, 추수감사절, 성탄절')],'n2')))
page('community','목장','함께 삶을 나누는 작은 가족, 목장 안내입니다.',
 H('Live in Community','목장','우리는 주일에만 만나지 않습니다. 함께 먹고, 기도하고, 서로의 삶을 나누는 가족입니다.',('lawn','교회 마당에 둘러앉은 성도들'),CALL),
 S2('What is it?','목장은 이런 곳입니다',tx('목장은 영적인 가족입니다. 목자가 섬기며 말씀과 기도로 서로의 믿음을 돌봅니다. 목장마다 선교지를 품고 함께 기도하며 후원합니다.'),'soft'),
 S('Join','함께하려면',steps([('바나바 교육을 마칩니다','3주 과정입니다. <a href="@/welcome/">새가족 안내</a>'),('목장을 만납니다','목자와 인도자의 도움을 받으며, 직접 고르실 수도 있습니다.'),('함께 살아갑니다','삶을 나누고 서로를 위해 기도합니다.')])))
# --- 섬김
page('serve','섬김의 자리','예배, 다음세대, 봉사 등 섬김의 자리를 소개합니다.',
 H('Serve','섬김의 자리','교회와 양주의 이웃을 사랑으로 섬깁니다. 받은 은사대로 함께해 주세요.',('dining','봉사자들이 섬기는 3층 식당'),CALL),
 '<section class="s soft"><div class="w tm"><div class="cl"><img src="@/assets/img/f/serve-a.webp?v=3" alt="아이들과 함께 찬양하는 선생님" loading="lazy"><img src="@/assets/img/f/serve-b.webp?v=3" alt="함께 찬양하는 성도들" loading="lazy"></div><div>'+T('Find your team','이런 자리가 있습니다')+acc([('예배와 찬양','예배 안내, 주차 안내, 예배찬양팀(싱어, 키보드, 기타, 드럼), 임마누엘찬양대'),('미디어','자막, 영상, 사진, 홈페이지'),('다음세대 교사','영아부, 유치부, 아동부, 청소년부 ‘하다’, 청년부'),('새가족과 양육','새가족부, 새가족 교육, 삶 공부'),('전도와 선교','전도대, 온라인 전도, 단기선교 기획'),('봉사와 관리','주방 봉사, 시설과 소방 관리, 비품 관리'),('중보기도','중보기도팀, 밴드 중보기도'),('행정과 재정','교회 행정, 재정')])+'</div></div></section>',
 S2('Before you start','시작하기 전에',tx('교회 사역은 생명의 삶을 마친 뒤 시작할 수 있습니다. 어떤 자리가 맞을지 함께 찾아 드리겠습니다.')+btns(A('@/courses/','생명의 삶 안내'),A('@/pathway/','신앙의 길','l'))))
page('compassion','이웃 섬김과 국내선교','지역사회와 국내 교회, 단체를 섬깁니다.',
 H('Love our neighbors','이웃 섬김과 국내선교','지역사회를 돌보고, 작은 교회와 다음 세대를 세우는 단체들과 힘을 모읍니다.',('house','세움교회 건물')),
 S2('Together with','함께하는 곳',ul(['서기연(서울대 기독학생연합)','벧엘 영성 쉼터, 은퇴 목회자 섬김 사역 (동두천)','세움 선교원','세움기독학교']),'soft'),
 S2('Partners','협력하는 곳',ul(['CTS 기독교방송','요셉 국제학교','NGO 우리','와이즈 뮤직 오케스트라'])+btns(A('@/missions/','해외선교','l'),A('@/culture/','문화선교','l'))))
page('missions','해외선교','세움교회 해외선교 안내입니다.',
 H('To the ends of the earth','해외선교','교회와 목장이 함께 선교지를 품고 후원하며 기도합니다.'),
 S2('Our calling','땅끝까지',tx('온 천하에 다니며 복음을 전하라고 하신 주님의 명령에 순종합니다. 사람과 물질과 기도로 선교를 돕습니다.')+'<p class="q">오직 성령이 너희에게 임하시면 너희가 권능을 받고 예루살렘과 온 유대와 사마리아와 땅 끝까지 이르러 내 증인이 되리라<cite>사도행전 1장 8절, 개역개정</cite></p>','soft'),
 S2('Where we serve','함께하는 곳',ul(['NGO 우리 (르완다)','RZM 선교회 (터키 난민 사역)','아시아, 아프리카, 중남미의 선교지'])+tx('선교사님들의 안전을 위해 이름은 적지 않습니다. 기도 제목은 목장에서 함께 나눕니다.')))
page('culture','문화선교','음악, 스포츠, 커피, 실버대학 등 문화로 이웃을 만납니다.',
 H('Culture & Community','문화선교','음악과 운동, 커피와 배움으로 이웃을 만납니다.',('cafe','1층 카페 마노아'),CALL),
 S('What we do','이런 모임을 열어 왔습니다',acc([('쿰 오케스트라','바이올린, 첼로, 플루트, 클라리넷, 색소폰을 함께 연주합니다.'),('운동 모임','농구, 탁구, 테니스, 등산, 당구, 골프로 함께 땀 흘립니다.'),('커피 교실','바리스타 교육과 커피를 좋아하는 분들의 모임입니다.'),('실버대학','스마트폰 강좌, 건강 체조, 노래교실, 국내 여행을 함께합니다.'),('세움 피터팬 스쿨','놀이로 상상력을 키우는 어린이 프로그램입니다.'),('방과후 교실','세움기독학교 계절학교와 함께합니다.'),('다문화 가정 지원','영어 예배, 바자회, 법률 지원으로 다문화 가정을 돕습니다.')])+tx('지금 모이는 때와 신청 방법은 전화로 안내해 드립니다.'),'soft'))
# --- 소식
page('events','모임과 일정','다가오는 예배와 모임 일정입니다.',
 H('Events','모임과 일정','다가오는 모임을 날짜 순서로 보여 드립니다.','',A('@/gather/','예배 시간 모두 보기','l')),
 S('Coming up','다가오는 모임','<ul class="nx" data-next="10"></ul>'+tx('평일 새벽기도는 오전 5시 30분, 4층 본당에서 있습니다. 명절이나 절기에는 시간이 바뀔 수 있습니다.'),'soft'),
 S('Always open','언제든 함께해요',grid([('news-haggadah','Haggadah','목요 하가다 기도회','매주 목요일 저녁 8시에 모입니다.'),('pathway','The Pathway','신앙의 길','바나바 교육과 삶 공부 안내입니다.'),('prayer','Prayer','기도 부탁하기','기도가 필요하신 일을 적어 주세요.')])))
page('news','세움 소식','세움교회의 새 소식입니다.',
 H('News','세움 소식','함께 기뻐하고 함께 기도할 소식입니다.'),
 '<section class="s soft"><div class="w"><div class="sr" style="margin-top:0"><a href="@/news-sijo/"><b>세움기독학교 학생 세 명, 중앙학생시조백일장 수상</b><p>2026년 7월 17일</p></a><a href="@/news-haggadah/"><b>목요 하가다 기도회를 시작합니다</b><p>2025년 4월 14일</p></a></div>'+btns(A('@/bulletin/','주보','l'),A(YT,'유튜브','l'))+'</div></section>')
page('news-sijo','중앙학생시조백일장 수상','세움기독학교 학생 세 명이 제12회 중앙학생시조백일장에서 상을 받았습니다.',
 H('Well done!','학생 세 명, 중앙학생시조백일장 수상','2026년 7월 17일'),
 S2('The story','수상 소식',tx('세움기독학교에 다니는 우리 교회 학생 세 명이 제12회 중앙학생시조백일장에서 나란히 상을 받았습니다.','한 학생은 초등부 대상(교육부장관상)과 시조암송경연대회 최우수상을 함께 받았습니다. 다른 두 학생도 우수상과 장려상을 받았습니다.','대회는 2026년 7월 11일 서울 조계사 전통문화예술공연장에서 열렸고, 전국에서 195명이 현장에 모였습니다. 하나님이 주신 재능으로 귀한 열매를 맺은 아이들을 함께 축하해 주세요.')+btns(A('https://www.joongang.co.kr/article/25444451','중앙일보 기사 보기'),A('@/school/','세움기독학교','l')),'soft'))
page('news-haggadah','목요 하가다 기도회','매주 목요일 저녁 8시, 하가다 기도회로 모입니다.',
 H('Haggadah','목요 하가다 기도회','매주 목요일 저녁, 누구나 함께할 수 있는 기도모임입니다. 이웃에게도 소개해 주세요.'),
 S('When & where','모이는 때',rows([('하가다 기도회','오후 8:00','목요일, 3층 비전소강당')])+tx('초등 고학년부터 어른까지, 숟가락 들 힘이 있으신 모든 분을 환영합니다.')+vids([('uA3tLpoSyNo','하가다 기도회 소개 영상')]).replace('"vd"','"vd one"')+btns(A('https://www.youtube.com/playlist?list=PLEM0xf_nMweoG60J5PLpJvPEV0XzJvI-y','하가다 영상 모두 보기','l')),'soft'))
page('bulletin','주보','세움교회 주보 안내입니다.',
 H('Bulletin','주보','주보는 지금 교회 홈페이지의 주보 게시판에서 보실 수 있습니다.','',A('https://seumch.org/Board/Index/68','주보 게시판 열기')+A('@/events/','모임과 일정','l')))
page('search','찾기','세움교회 홈페이지에서 찾기',H('Search','무엇을 찾으세요?'),'<section style="padding-bottom:90px"><div class="w"><form class="fm" role="search" style="margin-top:0"><label>찾을 말<input id="sq" name="q" type="search" placeholder="예: 주차, 유아세례, 새벽기도"></label><div class="btns" style="margin-top:0"><button class="btn">찾기</button></div></form><div class="sr" id="sr"></div></div></section>')
FONT='<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700&display=swap" rel="stylesheet"><link href="https://cdn.jsdelivr.net/gh/wanteddev/wanted-sans@v1.0.3/packages/wanted-sans/fonts/webfonts/variable/split/WantedSansVariable.min.css" rel="stylesheet">'
U='https://stitch-jj.github.io/seum-church-web/'
OG=f'<meta property="og:type" content="website"><meta property="og:site_name" content="양주 세움교회"><meta property="og:image" content="{U}assets/img/og.jpg?v=2"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
def group(s):
    s={'news-sijo':'news','news-haggadah':'news'}.get(s,s)
    for en,ko,l in MENU:
        if s in dict(l): return en,ko,l,s
IDX=[]
for s,(t,d,b) in P.items():
    r='../'; g=group(s); b=b.replace('@/',r)
    cr='' if 'fb top' in b else f'<div class="w crumb"><a href="{r}">첫 화면</a>'+(f' &nbsp;/&nbsp; <a href="{r}{g[2][0][0]}/">{g[1]}</a>' if g else '')+'</div>'
    more=''
    if g: more=f'<section class="more"><div class="w">{T(g[0],g[1]+" 더 보기")}<div class="in">'+''.join(f'<a href="{r}{x}/"'+(' aria-current="page"' if x==s else '')+f'>{k}</a>' for x,k in g[2])+'</div></div></section>'
    doc=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} | 양주 세움교회</title><meta name="description" content="{d}"><meta property="og:title" content="{t} | 양주 세움교회"><meta property="og:description" content="{d}">{OG}<meta name="theme-color" content="#000000">{FONT}<link rel="stylesheet" href="{r}assets/site.css?v=7"></head><body class="sub">{head(r)}<main class="pg">{cr}{b}{more}</main>{foot(r)}<script src="{r}assets/site.js?v=5" data-root="{r}"></script></body></html>'''
    os.makedirs(ROOT+s,exist_ok=True); open(ROOT+s+'/index.html','w').write(doc)
    if s!='search': IDX.append([s+'/',NAME.get(s,''),t,re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',b))).strip()])
IDX.append(['tour/','둘러보기 3D','교회 둘러보기','1층 카페 마노아 선교원 2층 강당 영아부실 기독학교 교실 3층 식당 중고등부실 세미나실 4층 본당 로비 자모실 방송실 건물 안을 미리 둘러보세요'])
open(ROOT+'assets/search.js','w').write('window.SEUM='+json.dumps(IDX,ensure_ascii=False))
print(len(P),'쪽')

# --- 첫 화면
f=ROOT+'index.html'; t=open(f).read()
if '<!--머리글-->' in t: t=re.sub(r'<!--머리글-->.*?<!--머리글 끝-->',lambda m:head(''),t,flags=re.S); t=re.sub(r'<!--아래글-->.*?<!--아래글 끝-->',lambda m:foot(''),t,flags=re.S)
else:
    t=re.sub(r'<header>.*?</header>',lambda m:head(''),t,count=1,flags=re.S); t=re.sub(r'<footer id="footer">.*?</footer>',lambda m:foot(''),t,count=1,flags=re.S)
    t=t.replace('</head>','<link rel="stylesheet" href="assets/site.css?v=7">\n</head>',1)
    t=re.sub(r"    document\.getElementById\('mob-toggle'\).*?\n    \}\);\n    function closeMobileNav\(\) \{[^\n]*\n","    function closeMobileNav() {}\n    if (location.hash === '#visit') addEventListener('load', openVisitModal);\n",t,flags=re.S)
    k=t.rindex('</body>'); t=t[:k]+'<script src="assets/site.js?v=5" data-root=""></script>\n'+t[k:]
hm='<!--더하기--><div class="pg home">'+S('Latest Teaching','가장 최근 주일예배',big(L_SUN,'@/assets/img/p/teach.webp?v=1','누르면 가장 최근 예배가 나옵니다')+btns(A('@/teachings/','말씀 모두 보기','l')),'dark')+S('Find your place','함께할 자리를 찾아 보세요',grid([('community','Live in Community','목장','함께 먹고, 기도하고, 삶을 나누는 작은 가족입니다.',('community','집 앞에 둘러앉아 웃는 목장 식구들')),('kids','Next Generation','다음세대','영아부부터 청년까지 나이에 맞는 예배가 있습니다.',('kids','선생님 말씀을 듣는 아이들')),('serve','Serve','섬김의 자리','교회와 양주의 이웃을 사랑으로 섬깁니다.',('serve','마당에서 찬양으로 섬기는 성도들'))]))+S('Coming up','다가오는 모임','<ul class="nx" data-next="5"></ul>'+btns(A('@/events/','모임과 일정 모두 보기','l')),'soft')+'</div><!--더하기 끝-->'
hm=hm.replace('@/','')
if '<!--더하기-->' in t: t=re.sub(r'<!--더하기-->.*?<!--더하기 끝-->',lambda m:hm,t,flags=re.S)
else:
    i=t.index('<section id="connect"'); t=t[:i]+hm+'\n  '+t[i:]
i=t.index('<section id="connect"'); j=t.index('</section>',i)
card=lambda en,ko,d,btn:f'<div class="charcoal-bar"><div><h3><span class="en" lang="en">{en}</span><span class="ko">{ko}</span></h3><p>{d}</p></div>{btn}</div>'
t=t[:i]+'<section id="connect" class="charcoal-stack">'+card('First time here?','처음 오셨나요?','주차, 아이 예배, 자모실까지 우리 가족에게 맞는 길을 알려 드립니다.','<button type="button" class="btn-blue" onclick="openVisitModal()">맞춤 동선 안내</button>')+card('Need prayer?','기도가 필요하신가요?','기도 제목을 적어 주세요. 함께 기도하겠습니다.','<a class="btn-blue" href="prayer/#ask">기도 부탁하기</a>')+card('Find us','오시는 길','경기도 양주시 고덕로 139번길 36-6. 현관 앞에 새가족 전용 주차장이 있습니다.','<a class="btn-blue" href="visit/">지도 보기</a>')+t[j:]
for x,y in (('주일 1부 · 2부 예배','gather/'),('다음세대 동시예배','kids/'),('청년대학부 예배','youngadults/'),('4층 자모실 · 온라인 예배','teachings/')): t=t.replace(f'<h3>{x}</h3>',f'<h3><a href="{y}">{x}</a></h3>')
t=t.replace('세움교회 2층 소강당','세움교회 2층 예배실')
t=re.sub(r'(assets/site\.(?:css|js))\?v=\d+',r'\1?v=7',t); open(f,'w').write(t)

t=open(f).read(); t=re.sub(r'\s*<meta (?:property="og:[^>]*|name="twitter:[^>]*)>','',t)
t=re.sub(r'(<title>)[^<]*(</title>)',lambda m:m[1]+'양주 세움교회 | SEUM CHURCH'+m[2]+'\n<meta property="og:title" content="양주 세움교회"><meta property="og:description" content="하나님을 사랑하고, 사람을 세우며, 양주를 섬기는 교회. 주일예배 오전 9시, 11시">'+OG+f'<meta property="og:url" content="{U}">',t,count=1)
t=t.replace('청소년부 세움다함(','청소년부 ‘하다’('); open(f,'w').write(t)
