(function(){
var d=document,h=d.documentElement,R=d.currentScript.getAttribute('data-root')||'';
var m=d.getElementById('mm'),b=d.getElementById('mm-open'),x=d.getElementById('mm-close');
function set(o){m.classList.toggle('on',o);h.classList.toggle('mm-on',o);b.setAttribute('aria-expanded',o);if(o)x.focus();else b.focus({preventScroll:true})}
b.onclick=function(){set(true)};x.onclick=function(){set(false)};
m.addEventListener('click',function(e){if(e.target.closest('a')){m.classList.remove('on');h.classList.remove('mm-on')}});
m.addEventListener('keydown',function(e){if(e.key!=='Tab')return;var f=[].filter.call(m.querySelectorAll('a,button,input,summary'),function(n){return n.offsetParent});if(e.shiftKey&&d.activeElement===f[0]){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&d.activeElement===f[f.length-1]){e.preventDefault();f[0].focus()}});
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&m.classList.contains('on'))set(false)});
// 영상: 누르면 그 자리에서 재생
d.addEventListener('click',function(e){var v=e.target.closest('[data-v]');if(!v)return;var f=d.createElement('iframe'),id=v.dataset.v;
f.src='https://www.youtube-nocookie.com/embed/'+(id.length>11?'videoseries?list='+id+'&':id+'?')+'autoplay=1&rel=0&playsinline=1';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title=v.textContent.trim()||'영상';f.style.cssText='display:block;width:100%;aspect-ratio:16/9;border:0';
var i=v.querySelector('i');var w=d.createElement('div');w.className=v.className;w.style.cursor='default';w.append(f);var s=v.querySelector('span');if(s)w.append(s);v.replaceWith(w);f.focus()});
// 다가오는 모임
var W=[[0,'9:00','주일 1부 예배','4층 본당'],[0,'10:30','영아부 예배','2층 영아부실'],[0,'11:00','주일 2부 예배','4층 본당'],[0,'11:00','유치부, 아동부, 청소년부 예배','1층 선교원, 2층 강당, 3층'],[0,'13:20','청년대학부 예배','2층 예배실'],[-1,'14:00','찬양 예배','4층 본당'],[3,'19:20','수요기도회','4층 본당'],[4,'20:00','목요 하가다 기도회','3층 비전소강당'],[5,'21:00','금요기도회 (자율 개인 찬양예배)','4층 본당']];
function kst(){var n=new Date();return new Date(n.getTime()+(n.getTimezoneOffset()+540)*6e4)}
function list(n){var t=kst(),o=[];for(var i=0;i<9&&o.length<n;i++){var a=new Date(t.getFullYear(),t.getMonth(),t.getDate()+i);W.forEach(function(w){var ls=w[0]===-1?(a.getDay()===0&&new Date(a.getFullYear(),a.getMonth(),a.getDate()+7).getMonth()!==a.getMonth()):a.getDay()===w[0];if(!ls)return;var p=w[1].split(':'),s=new Date(a);s.setHours(+p[0],+p[1]);if(s<=t)return;if(o.length<n)o.push([s,w])})}return o}
d.querySelectorAll('[data-next]').forEach(function(u){var D='일월화수목금토';list(+u.dataset.next).forEach(function(e){var s=e[0],w=e[1],H=s.getHours(),li=d.createElement('li');[['em',(s.getMonth()+1)+'월 '+s.getDate()+'일 '+D[s.getDay()]+'요일'],['b',w[2]],['span',(H<12?'오전 ':'오후 ')+(H>12?H-12:H)+'시'+(s.getMinutes()?' '+s.getMinutes()+'분':'')+', '+w[3]]].forEach(function(q){var c=d.createElement(q[0]);c.textContent=q[1];li.append(c)});u.append(li)})});
// 이메일로 보내기
d.querySelectorAll('form[data-mail]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var t=[];f.querySelectorAll('input,textarea').forEach(function(i){if(i.value.trim())t.push(i.name+': '+i.value.trim())});location.href='mailto:seumch.org@gmail.com?subject='+encodeURIComponent(f.dataset.mail)+'&body='+encodeURIComponent(t.join('\n'))})});
d.querySelectorAll('[data-copy]').forEach(function(c){c.addEventListener('click',function(){var t=c.textContent;navigator.clipboard.writeText(c.dataset.copy).then(function(){c.textContent='복사했습니다';setTimeout(function(){c.textContent=t},1800)})})});
// 검색
var sr=d.getElementById('sr');if(sr){var q=new URLSearchParams(location.search).get('q')||'';var inp=d.getElementById('sq');inp.value=q;
var run=function(s){s=s.trim().toLowerCase();sr.textContent='';if(!s)return;var k=s.split(/\s+/),P=window.SEUM||[];var r=P.map(function(p){var a=(p[1]+' '+p[2]).toLowerCase(),c=p[3].toLowerCase(),n=0;k.forEach(function(w){n+=a.indexOf(w)>=0?10:c.indexOf(w)>=0?1:-99});return[n,p]}).filter(function(z){return z[0]>0}).sort(function(a,b){return b[0]-a[0]});
var c=d.createElement('p');c.textContent=r.length?'찾은 곳 '+r.length+'곳':'찾은 내용이 없습니다. 다른 말로 찾아 보시거나 031-865-0091로 전화해 주세요.';c.setAttribute('role','status');sr.append(c);
r.forEach(function(z){var p=z[1],a=d.createElement('a'),t=d.createElement('b'),y=d.createElement('p');a.href=R+p[0];t.textContent=p[2];var i=p[3].toLowerCase().indexOf(k[0]);y.textContent=(i>40?'… ':'')+p[3].substr(Math.max(0,i-40),110)+' …';a.append(t,y);sr.append(a)})};
var sc=d.createElement('script');sc.src=R+'assets/search.js?v=1';sc.onload=function(){run(q)};d.body.append(sc);inp.form.addEventListener('submit',function(e){e.preventDefault();history.replaceState(null,'','?q='+encodeURIComponent(inp.value));run(inp.value)})}
// 성도 로그인: 견본을 볼 때만 보임 (주소 끝 ?app=1)
var ap=/[?&]app=1/.test(location.search);try{if(ap)sessionStorage.setItem('seum-app','1');ap=ap||sessionStorage.getItem('seum-app')==='1'}catch(x){}
var mb=d.getElementById('mm-open');if(ap&&mb){var la=d.createElement('a');la.className='sh-in-app';la.href=mb.closest('.sh').querySelector('.sh-logo').getAttribute('href')+'app/';la.textContent='성도 로그인';mb.before(la)}
})();
