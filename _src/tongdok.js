// 링크로만 열리는 통독 복사 페이지(365/index.html)와 달마다 잠근 글(365/m01.bin ~ m12.bin)을 만든다.
// 옛 주소 tongdok/에는 새 주소로 넘겨 주는 쪽만 둔다.
// 쓰는 법: node _src/tongdok.js <통독365-전체.json> <링크 파일> <첫 일차> <끝 일차> [내보낼 파일]
// 글은 잠근 채로 넣고, 여는 열쇠는 링크의 # 뒤에만 있다. 글 원본과 링크 파일은 이 저장소 밖에 둔다. 이 저장소는 누구나 볼 수 있다.
// 링크 파일이 없으면 새로 만든다. 있으면 그 열쇠를 이어 써서, 이미 나눠 준 링크가 그대로 열린다.
// 링크 파일 첫 줄은 나눠 줄 짧은 링크(# 뒤 8글자), 둘째 줄은 처음에 나눠 준 긴 링크(24글자)다. 짧은 링크가 없으면 더해 적는다.
// 모양은 _src/tongdok.html에서 고친다.
const fs=require('fs'),path=require('path'),c=require('crypto');
const SITE='https://stitch-jj.github.io/seum-church-web/';
const [,,src,link,a,b,out=path.join(__dirname,'..','365','index.html')]=process.argv;
if(!b){console.error('쓰는 법: node _src/tongdok.js <통독365-전체.json> <링크 파일> <첫 일차> <끝 일차> [내보낼 파일]');process.exit(1)}
const root=path.resolve(__dirname,'..')+path.sep;
for(const f of [src,link])if(path.resolve(f).startsWith(root)){console.error('원본과 링크 파일은 저장소 밖에 두어야 합니다: '+f);process.exit(1)}
const AZ='ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789';
const pick=n=>Array.from({length:n},()=>AZ[c.randomInt(AZ.length)]).join(''),had=fs.existsSync(link)?fs.readFileSync(link,'utf8'):'';
const find=n=>(had.match(new RegExp('#([A-Za-z0-9]{'+n+'})(?![A-Za-z0-9])'))||[])[1];
if(had&&!find(24)){console.error('링크 파일에서 열쇠를 찾지 못했습니다.');process.exit(1)}
const key=find(24)||pick(24),short=find(8)||pick(8);
if(!find(24)||!find(8))fs.writeFileSync(link,SITE+'365/#'+short+'\n처음 주소(이것도 열림): '+SITE+'tongdok/#'+key+'\n');
const D=JSON.parse(fs.readFileSync(src,'utf8')).filter(x=>x.일차>=+a&&x.일차<=+b).map(x=>({n:x.일차,ref:x.본문,ttl:x.제목,t:x.붙여넣을글}));
if(!D.length){console.error('그 사이에 글이 없습니다.');process.exit(1)}
// 잠글 때 쓰는 값을 글에서 뽑아, 글이 그대로면 파일도 그대로다(고친 달만 바뀐다)
const raw=c.createHash('sha256').update(key).digest();
const lock=o=>{const s=JSON.stringify(o),iv=c.createHmac('sha256',raw).update(s).digest().subarray(0,12),k=c.createCipheriv('aes-256-gcm',raw,iv);return Buffer.concat([iv,k.update(s,'utf8'),k.final(),k.getAuthTag()])};
// 진짜 열쇠를 짧은 링크의 여덟 글자로 한 번 더 잠가 페이지에 넣는다
const salt='seum-365-2027',turns=600000,wrap=(()=>{const k=c.pbkdf2Sync(short,salt,turns,32,'sha256'),iv=c.createHmac('sha256',raw).update(short).digest().subarray(0,12),e=c.createCipheriv('aes-256-gcm',k,iv);return Buffer.concat([iv,e.update(raw),e.final(),e.getAuthTag()]).toString('base64')})();
const no=D.filter(x=>!x.ref||!x.ttl||!x.t).map(x=>x.n);if(no.length)console.log('본문이나 제목이 빈 날: '+no.join(', '));
const dir=path.dirname(out);fs.mkdirSync(dir,{recursive:true});for(const f of fs.readdirSync(dir))if(/^m\d\d\.bin$/.test(f))fs.unlinkSync(path.join(dir,f));
const by={},v={};for(const x of D){const m=String(new Date(Date.UTC(2027,0,x.n)).getUTCMonth()+1).padStart(2,'0');(by[m]=by[m]||{})[x.n]=x.t}
let size=0;for(const m of Object.keys(by).sort()){const b=lock(by[m]);v[m]=c.createHash('sha256').update(b).digest('hex').slice(0,8);size+=b.length;fs.writeFileSync(path.join(dir,'m'+m+'.bin'),b)}
const html=fs.readFileSync(path.join(__dirname,'tongdok.html'),'utf8').replace('/*LOCK*/',()=>JSON.stringify({v,salt,turns,key:wrap,list:lock(D.map(({n,ref,ttl})=>({n,ref,ttl}))).toString('base64')}));
for(const x of D)for(const s of [x.ttl,x.t.slice(60,90),key,short])if(s&&html.includes(s))throw new Error(x.n+'일차 글이나 열쇠가 드러나 있습니다');
fs.writeFileSync(out,html);
// 옛 주소로 들어오면 열쇠를 그대로 들고 새 주소로 넘어간다
const meta=html.match(/<meta property="og:title".*/)[0],old=path.join(dir,'..','tongdok');fs.mkdirSync(old,{recursive:true});
fs.writeFileSync(path.join(old,'index.html'),'<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8">\n<title>세움 365 성경 통독</title>\n<meta name="robots" content="noindex,nofollow">\n'+meta+'\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<script>location.replace("../365/"+location.hash)</script>\n</head><body><p><a href="../365/">세움 365 성경 통독 열기</a></p></body></html>\n');
console.log(D.length+'일치 ('+D[0].n+'~'+D[D.length-1].n+'일차) 잠금, 페이지 '+Math.round(html.length/1024)+'KB, 글 '+Object.keys(by).length+'달치 '+Math.round(size/1024)+'KB, '+path.relative(process.cwd(),out));
