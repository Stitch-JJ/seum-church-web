import threading,http.server,functools,os
from playwright.sync_api import sync_playwright
R='/home/claude/seum-church-web'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R)); threading.Thread(target=s.serve_forever,daemon=True).start()
U=f'http://127.0.0.1:{s.server_port}/app/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',proxy={'server':os.environ['HTTPS_PROXY'],'bypass':'127.0.0.1'},args=['--ignore-certificate-errors'])
    g=b.new_page(viewport={'width':390,'height':844}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.set_default_timeout(5000)
    ok=lambda n,c:print('O' if c else 'X',n); T=lambda:g.inner_text('#app'); N=lambda v:g.click(f'.tabs [data-go={v}]')
    W=lambda k:g.click(f'#bar [data-who={k}]'); C=lambda t:g.get_by_role('button',name=t,exact=True).first.click()
    g.goto(U+'#member/read'); g.wait_for_timeout(900)
    ok('권한별 예시 글','권한별 화면 예시입니다' in g.inner_text('#bar')); ok('성도만은 전환 없음',g.locator('.sw').count()==0)
    ok('사랑 목장 나눔 안 보임','출근길' not in T()); ok('질문','교역자가 드리는' in T()); ok('묵상 위치',T().index('이번 주 나의 통독')<T().index('교역자 통독 나눔')<T().index('온유 목장 나눔'))
    g.click('[data-a=wd][data-i="9"]'); C('읽었음'); ok('9일 고침','on' in g.get_attribute('[data-a=wd][data-i="9"]','class')); g.click('[data-a=wd][data-i="8"]'); C('안 읽었음'); ok('8일 고침','on' not in (g.get_attribute('[data-a=wd][data-i="8"]','class') or '').split()); ok('앞날 잠김',g.is_disabled('[data-a=wd][data-i="12"]'))
    g.fill('#po','쓰던 글'); g.click('[data-a=amen] >> nth=0'); ok('쓰던 글 남음',g.input_value('#po')=='쓰던 글'); C('올리기'); ok('나눔 시간','오늘 오' in T() and g.input_value('#po')=='')
    g.click('[data-a=rep] >> nth=1'); g.fill('#rt','아멘입니다'); g.click('[data-a=repsend]'); ok('나눔 댓글','아멘입니다' in T())
    N('news'); ok('성도 글쓰기 없음','공지 신청하기' not in T() and '공지 쓰기' not in T())
    N('flock'); ok('사진 단추 없음','목장 사진 바꾸기' not in T()); ok('이번 주 모임','수요일 번개' in T() and '(목장모임)' in T()); C('불참'); C('모임 올리기'); ok('성도 목장모임 체크 없음',g.locator('#mc').count()==0); g.fill('#mn','산책'); g.fill('#mh','오후 3:00'); g.click('[data-a=madd]'); ok('모임 올림','산책' in T()); g.fill('#pt','시험'); C('기도 제목 올리기'); ok('기도','시험' in T())
    N('me'); C('고쳐 달라고 하기'); g.fill('#en','주소 바뀜'); C('보내기'); ok('정보 요청','내 정보' in T()); ok('기부금 영수증','기부금 영수증' in T())
    W('leader'); N('flock'); ok('목자 사진',g.locator('#phf').count()==1); g.set_input_files('#phf',R+'/assets/img/f/dining.webp'); g.wait_for_timeout(200); ok('사진 바뀜','blob:' in g.get_attribute('.ph','src')); C('모임 올리기'); ok('목장모임 체크',g.locator('#mc').count()==1); g.click('[data-a=mform]'); g.select_option('#pw','정은혜'); g.fill('#pt','대신 적음'); C('기도 제목 올리기'); ok('대신 적음','박소망 목자가 적음' in T())
    N('attend'); C('모두 왔어요'); g.click('[data-a=att][data-i="3"][data-v="못 왔어요"]'); g.fill('#wy3','출장'); g.click('[data-a=att][data-i="0"][data-v="온라인"]'); ok('까닭 남음',g.input_value('#wy3')=='출장'); g.click('[data-a=sendatt]')
    N('ask'); g.fill('#wh','온유 소식'); g.select_option('#wt','온유 목장'); C('신청하기'); ok('신청됨','온유 소식' in T())
    W('multi'); ok('두 버튼',g.inner_text('.sw').split()==['목자','교육부']); g.click('.sw [data-role=team]'); ok('부서 이름','Our Team 아동부' in T()); C('유치부'); ok('부서 바뀜','Our Team 유치부' in T() and '지난해 유치부' in T())
    N('dept'); ok('개인정보 없음','010' not in T()); g.click('[data-a=datt][data-v="왔어요"] >> nth=0'); g.click('[data-a=dsend]'); C('교육 자료'); g.fill('#fn','새 자료'); g.click('[data-a=fadd]'); g.fill('#cd','2월 1일'); g.fill('#ct','모임'); g.click('[data-a=cadd]'); ok('자료 일정','새 자료' in T() and '2월 1일' in T()); C('부서 명단'); ok('연락처 숨김','010' not in T()); g.click('[data-a=par]'); ok('연락처 보임','010' in T())
    g.reload(); g.wait_for_timeout(600); ok('다시 열어도 두 버튼',g.locator('.sw button').count()==2)
    g.goto(U+'#leader/ask'); g.reload(); g.wait_for_timeout(600); g.fill('#wh','결재 시험'); C('신청하기'); W('pastor'); N('okay'); ok('결재에 뜸','결재 시험' in T()); g.click('[data-a=non] >> nth=1'); ok('까닭 없으면 막힘','겨울성경학교 안내' in T()); C('승인하고 올리기'); ok('올라감','결재 시험' in T() and '교회 소식' in T()); W('member'); N('news'); ok('성도에게','결재 시험' in T()); W('leader'); N('ask'); ok('올라감 표시',g.locator('.step .on').count()==3)
    W('pastor'); N('word'); g.fill('#qq','새 질문?'); g.click('[data-a=question]'); g.fill('#mq','새 묵상'); g.click('[data-a=medit]'); C('사랑 목장'); ok('교역자는 다른 목장도','출근길' in T()); g.click('.sw [data-role=member]'); N('read'); ok('묵상 박힘','새 묵상' in T() and '새 질문?' in T())
    W('money'); ok('기부금 영수증 메뉴','기부금 영수증' in g.inner_text('.tabs')); print('오류',er)
