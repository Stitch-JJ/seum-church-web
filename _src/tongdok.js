// 링크로만 열리는 통독 복사 페이지(tongdok/index.html)와 달마다 잠근 글(tongdok/m01.bin ~ m12.bin)을 만든다.
// 쓰는 법: node _src/tongdok.js <통독365-전체.json> <링크 파일> <첫 일차> <끝 일차> [내보낼 파일]
// 글은 잠근 채로 넣고, 여는 열쇠는 링크의 # 뒤에만 있다. 글 원본과 링크 파일은 이 저장소 밖에 둔다. 이 저장소는 누구나 볼 수 있다.
// 링크 파일이 없으면 새로 만든다. 있으면 그 열쇠를 이어 써서, 이미 나눠 준 링크가 그대로 열린다.
// 모양은 _src/tongdok.html에서 고친다.
const fs=require('fs'),path=require('path'),c=require('crypto');
const SITE='https://stitch-jj.github.io/seum-church-web/tongdok/';
const [,,src,link,a,b,out=path.join(__dirname,'..','tongdok','index.html')]=process.argv;
if(!b){console.error('쓰는 법: node _src/tongdok.js <통독365-전체.json> <링크 파일> <첫 일차> <끝 일차> [내보낼 파일]');process.exit(1)}
const root=path.resolve(__dirname,'..')+path.sep;
for(const f of [src,link])if(path.resolve(f).startsWith(root)){console.error('원본과 링크 파일은 저장소 밖에 두어야 합니다: '+f);process.exit(1)}
const AZ='ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789';
if(!fs.existsSync(link))fs.writeFileSync(link,SITE+'#'+Array.from({length:24},()=>AZ[c.randomInt(AZ.length)]).join('')+'\n');
const key=(fs.readFileSync(link,'utf8').match(/#([A-Za-z0-9]{24})\s*$/)||[])[1];
if(!key){console.error('링크 파일에서 열쇠를 찾지 못했습니다.');process.exit(1)}
const D=JSON.parse(fs.readFileSync(src,'utf8')).filter(x=>x.일차>=+a&&x.일차<=+b).map(x=>({n:x.일차,ref:x.본문,ttl:x.제목,t:x.붙여넣을글}));
if(!D.length){console.error('그 사이에 글이 없습니다.');process.exit(1)}
// 잠글 때 쓰는 값을 글에서 뽑아, 글이 그대로면 파일도 그대로다(고친 달만 바뀐다)
const raw=c.createHash('sha256').update(key).digest();
const lock=o=>{const s=JSON.stringify(o),iv=c.createHmac('sha256',raw).update(s).digest().subarray(0,12),k=c.createCipheriv('aes-256-gcm',raw,iv);return Buffer.concat([iv,k.update(s,'utf8'),k.final(),k.getAuthTag()])};
const no=D.filter(x=>!x.ref||!x.ttl||!x.t).map(x=>x.n);if(no.length)console.log('본문이나 제목이 빈 날: '+no.join(', '));
const dir=path.dirname(out);fs.mkdirSync(dir,{recursive:true});for(const f of fs.readdirSync(dir))if(/^m\d\d\.bin$/.test(f))fs.unlinkSync(path.join(dir,f));
const by={},v={};for(const x of D){const m=String(new Date(Date.UTC(2027,0,x.n)).getUTCMonth()+1).padStart(2,'0');(by[m]=by[m]||{})[x.n]=x.t}
let size=0;for(const m of Object.keys(by).sort()){const b=lock(by[m]);v[m]=c.createHash('sha256').update(b).digest('hex').slice(0,8);size+=b.length;fs.writeFileSync(path.join(dir,'m'+m+'.bin'),b)}
const html=fs.readFileSync(path.join(__dirname,'tongdok.html'),'utf8').replace('/*LOCK*/',()=>JSON.stringify({v,list:lock(D.map(({n,ref,ttl})=>({n,ref,ttl}))).toString('base64')}));
for(const x of D)for(const s of [x.ttl,x.t.slice(60,90),key])if(s&&html.includes(s))throw new Error(x.n+'일차 글이나 열쇠가 드러나 있습니다');
fs.writeFileSync(out,html);
console.log(D.length+'일치 ('+D[0].n+'~'+D[D.length-1].n+'일차) 잠금, 페이지 '+Math.round(html.length/1024)+'KB, 글 '+Object.keys(by).length+'달치 '+Math.round(size/1024)+'KB, '+path.relative(process.cwd(),out));
