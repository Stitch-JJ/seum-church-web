import threading,http.server,functools,os
from playwright.sync_api import sync_playwright
R='/home/claude/seum-church-web'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R)); threading.Thread(target=s.serve_forever,daemon=True).start()
U=f'http://127.0.0.1:{s.server_port}/app/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',proxy={'server':os.environ['HTTPS_PROXY'],'bypass':'127.0.0.1'},args=['--ignore-certificate-errors','--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream'])
    g=b.new_page(viewport={'width':390,'height':844}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.set_default_timeout(5000)
    ok=lambda n,c:print('O' if c else 'X',n); T=lambda:g.inner_text('#app'); N=lambda v:g.click(f'.tabs [data-go={v}]')
    W=lambda k:g.click(f'#bar [data-who={k}]'); C=lambda t:g.get_by_role('button',name=t,exact=True).first.click()
    import wave,struct; w=wave.open('/tmp/v.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000); w.writeframes(b'\0\0'*8000); w.close()
    R=lambda k:g.click(f'#bar [data-role={k}]')
    g.goto(U); g.wait_for_timeout(900); C('카카오로 시작하기'); ok('First time 없음','First time' not in T() and 'Found you' in T()); C('시작하기')
    for k in ('member','leader','team','pastor','money'):
        R(k); ok(k+' 안에 탭 없음',g.locator('.sw').count()==0); ok(k+' 맨 위 탭 5',g.locator('#bar [data-role]').count()==5)
    C('두 일을 맡은 분 예시'); ok('맨 위 탭 2',g.locator('#bar [data-role]').all_inner_texts()==['목자','교육부']); R('team'); ok('교육부 화면','Our Team' in T()); g.reload(); g.wait_for_timeout(700); ok('새로 열어도 2',g.locator('#bar [data-role]').count()==2); C('모든 권한 보기'); ok('다시 5',g.locator('#bar [data-role]').count()==5)
    R('member'); N('flock'); t=T(); ok('날짜 없음','1월 9일' not in t); ok('한 이름 아래',t.split('함께 기도해요')[1].split('일주일이')[0].count('김하늘')==1); ok('장기 표시','장기' in t)
    x=g.locator('#pl').bounding_box(); y=g.locator('[data-a=pray1]').bounding_box(); ok('장기 칸이 왼쪽',x['x']<y['x'] and abs(x['y']+12-y['y']-25)<12)
    g.fill('#pt','시험 장기'); g.check('#pl'); C('기도 제목 올리기'); ok('더해짐',T().split('함께 기도해요')[1].split('일주일이')[0].count('김하늘')==1 and '시험 장기' in T()); g.click('[data-a=prdel] >> nth=0'); ok('내리기','새 직장' not in T())
    N('read'); C('녹음 올리기'); ok('녹음 칸','녹음 시작' in T()); g.set_input_files('#rcf','/tmp/v.wav'); g.wait_for_timeout(150); C('목장 나눔에 올리기'); ok('나눔에 소리',g.locator('.post audio').count()==1)
    C('녹음 올리기'); C('녹음 시작'); g.wait_for_timeout(900); C('멈춤'); g.wait_for_timeout(500); ok('바로 녹음',g.locator('.recp audio').count()==1); C('목장 나눔에 올리기'); ok('소리 둘',g.locator('.post audio').count()==2); ok('오류 없음',not er)
    R('leader'); N('attend'); ok('참석 불참만','온라인' not in T() and '왔어요' not in T()); C('모두 참석'); g.click('[data-a=att][data-i="3"][data-v="불참"]'); ok('불참 사유','윤새벽 님 불참 사유' in T()); g.fill('#wy3','출장'); g.click('[data-a=sendatt]')
    R('pastor'); N('more'); g.click('.go [data-go=report]'); ok('점',g.locator('.dots').count()==8); ok('온유 5/6','출장' in T()); ok('총',g.locator('.tot').inner_text().replace('\n','')); print(g.locator('.tot').inner_text()); N('word'); ok('문구','모든 성도의 통독 화면에 표시됩니다.' in T() and '한 번만' not in T())
    R('team'); N('edu'); ok('교육 자료','자료' in T() and '일정' in T()); g.fill('#fn','새 공과'); g.click('[data-a=fadd]'); ok('자료 더함','새 공과' in T()); N('dept'); C('부서 명단'); C('명단 고치기'); g.fill('#d_m','새총무'); C('선생님 넣기'); g.fill('#d_t3','새선생'); C('학생 넣기'); g.fill('#d_s5','새학생'); g.click('[data-a=dsdel][data-i="0"]'); C('저장'); ok('명단 저장',all(k in T() for k in ('새총무','새선생','새학생')) and '가을' not in T()); C('명단 고치기'); g.fill('#d_m','없던일'); C('그만두기'); ok('그만두기','새총무' in T())
    print('오류',er)
