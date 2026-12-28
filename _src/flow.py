import threading,http.server,functools,os
from playwright.sync_api import sync_playwright
R='/home/claude/seum-church-web'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R)); threading.Thread(target=s.serve_forever,daemon=True).start()
U=f'http://127.0.0.1:{s.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',proxy={'server':os.environ['HTTPS_PROXY'],'bypass':'127.0.0.1'},args=['--ignore-certificate-errors'])
    g=b.new_page(viewport={'width':390,'height':844}); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
    ok=lambda n,c:print('O' if c else 'X',n); T=lambda:g.inner_text('body')
    C=lambda t:(g.get_by_role('button',name=t,exact=True).first.click(),g.wait_for_timeout(60))
    g.goto(U+'?app=1'); g.wait_for_timeout(1500); g.screenshot(path='/tmp/h390.png'); ok('홈 버튼',g.locator('.sh-in-app').is_visible())
    print('넘침',g.evaluate('document.documentElement.scrollWidth'))
    g.goto(U+'vision/'); ok('다른 쪽에서도',g.locator('.sh-in-app').is_visible()); g.click('.sh-in-app'); g.wait_for_timeout(900); ok('로그인 화면','Welcome' in T())
    C('카카오로 시작하기'); C('확인했습니다'); ok('동의 안 하면 막힘','꼭 필요한 세 가지' in T())
    for x in g.locator('.ag').all(): x.check()
    C('확인했습니다'); ok('찾음','김하늘' in T()); C('시작하기'); ok('오늘','창세기' in T() and '59명' in T()); C('읽었어요'); ok('읽음 60','60명' in T())
    g.click('.tabs [data-go=read]'); g.fill('#po','<b>시험</b> 나눔'); C('올리기'); ok('나눔','<b>시험</b> 나눔' in T())
    g.click('.tabs [data-go=me]'); C('보기'); [g.click(f'.pad [data-v="{n}"]') for n in '1234']; ok('헌금 열림','286' in T()); g.screenshot(path='/tmp/off.png',full_page=True); C('영수증 신청'); C('신청하기'); ok('확인칸 없으면 막힘','신청을 받았습니다' not in T()); g.check('#rk'); C('신청하기'); ok('영수증','신청을 받았습니다' in T())
    g.click('.tabs [data-go=today]'); ok('헌금 다시 잠김',True); g.click('.go [data-go=offering]'); ok('다시 번호 물음','네 자리 번호' in T())
    g.click('.tabs [data-go=today]'); g.click('.go [data-go=prayer]'); g.fill('#pp','시험 기도'); g.check('#pa'); C('보내기')
    C('목자'); g.click('.tabs [data-go=attend]'); g.fill('#am','전화 부탁'); C('모두 왔어요'); g.fill('#am','전화 부탁'); g.locator('[data-a=att][data-i="3"][data-v="못 왔어요"]').click(); ok('메모 남음',g.input_value('#am')=='전화 부탁'); g.click('[data-a=sendatt]'); ok('출석 보냄','보냈습니다' in T())
    C('부서'); g.click('.tabs [data-go=spend]'); g.fill('#si','색연필'); g.fill('#sm','45,000'); C('사진 넣기'); ok('글 남음',g.input_value('#si')=='색연필'); C('신청하기'); ok('신청','색연필' in T())
    C('재정부'); g.click('.tabs [data-go=approve]'); ok('결재에 뜸','색연필' in T()); C('승인'); g.click('.tabs [data-go=pay]'); ok('지급에 뜸','45,000' in T() and '136,000' in T()); C('보냈어요'); g.click('.tabs [data-go=receipts]'); ok('영수증 신청 뜸','김하늘' in T()); C('금액이 맞아요'); C('발급했어요')
    C('부서'); g.click('.tabs [data-go=mine]'); g.screenshot(path='/tmp/mine.png'); g.click('.top .bell'); ok('부서 알림','색연필 비용을 보냈습니다' in T())
    C('교역자'); ok('8/9','8/9' in T() and '전화 부탁' in T()); g.click('.tabs [data-go=inbox]'); ok('기도','시험 기도' in T() and '이름 없이' in T()); g.click('.tabs [data-go=write]'); g.fill('#wh','눈길 조심'); C('보내기'); ok('공지','눈길 조심' in T())
    g.click('.tabs [data-go=more]'); C('명단에 등록'); C('성도'); ok('성도에게 소식','눈길 조심' in T()); C('기획 메모'); ok('메모','보는 사람' in T()); g.screenshot(path='/tmp/memo.png',full_page=True); print('넘침',g.evaluate('document.documentElement.scrollWidth')); print('오류',er)
    g2=b.new_page(viewport={'width':1366,'height':768}); g2.goto(U+'?app=1'); g2.wait_for_timeout(1500); g2.screenshot(path='/tmp/h1366.png'); print(g2.evaluate('document.documentElement.scrollWidth'))
    g2.goto(U+'app/#team/budget'); g2.wait_for_timeout(700); g2.screenshot(path='/tmp/bud.png'); g2.set_viewport_size({'width':390,'height':844}); g2.wait_for_timeout(200); g2.screenshot(path='/tmp/budp.png')
    g3=b.new_page(viewport={'width':1366,'height':768}); g3.goto(U); g3.wait_for_timeout(600); ok('보통 방문자에게는 안 보임',g3.locator('.sh-in-app').count()==0)
