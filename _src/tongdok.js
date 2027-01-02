// 암호로 잠근 통독 복사 페이지(tongdok/index.html)를 만든다.
// 쓰는 법: node _src/tongdok.js <통독365-전체.json> <암호 파일> <첫 일차> <끝 일차> [내보낼 파일]
// 글 원본과 암호 파일은 이 저장소 밖에 둔다. 이 저장소는 누구나 볼 수 있다.
// 모양은 _src/tongdok.html에서 고친다. 암호 파일은 첫 줄이 암호다(띄어쓰기와 대소문자는 가리지 않는다).
const fs=require('fs'),path=require('path'),c=require('crypto');
const [,,src,pass,a,b,out=path.join(__dirname,'..','tongdok','index.html')]=process.argv;
if(!b){console.error('쓰는 법: node _src/tongdok.js <통독365-전체.json> <암호 파일> <첫 일차> <끝 일차> [내보낼 파일]');process.exit(1)}
const root=path.resolve(__dirname,'..')+path.sep;
for(const f of [src,pass])if(path.resolve(f).startsWith(root)){console.error('원본과 암호 파일은 저장소 밖에 두어야 합니다: '+f);process.exit(1)}
const word=fs.readFileSync(pass,'utf8').replace(/^\ufeff/,'').split(/\r?\n/)[0].normalize('NFC').replace(/\s/g,'').toLowerCase();
if(word.length<8){console.error('암호는 여덟 글자 이상이어야 합니다.');process.exit(1)}
const D=JSON.parse(fs.readFileSync(src,'utf8')).filter(x=>x.일차>=+a&&x.일차<=+b).map(x=>({n:x.일차,ref:x.본문,ttl:x.제목,t:x.붙여넣을글}));
if(!D.length){console.error('그 사이에 글이 없습니다.');process.exit(1)}
// 암호가 그대로면 이미 연 휴대폰에서 다시 묻지 않도록 먼저 쓰던 salt를 이어 쓴다
const turns=600000,was=fs.existsSync(out)&&(fs.readFileSync(out,'utf8').match(/"salt":"([^"]+)"/)||[])[1];
const salt=was?Buffer.from(was,'base64'):c.randomBytes(16),iv=c.randomBytes(12);
const k=c.createCipheriv('aes-256-gcm',c.pbkdf2Sync(word,salt,turns,32,'sha256'),iv);
const data=Buffer.concat([k.update(JSON.stringify(D),'utf8'),k.final(),k.getAuthTag()]);
const L=JSON.stringify({salt:salt.toString('base64'),turns,iv:iv.toString('base64'),data:data.toString('base64')});
const html=fs.readFileSync(path.join(__dirname,'tongdok.html'),'utf8').replace('/*LOCK*/',()=>L);
for(const x of D)for(const s of [x.ttl,x.t.slice(60,90)])if(s&&html.includes(s))throw new Error(x.n+'일차 글이 잠기지 않았습니다');
fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,html);
console.log(D.length+'일치 ('+D[0].n+'~'+D[D.length-1].n+'일차) 잠금, '+Math.round(html.length/1024)+'KB, '+path.relative(process.cwd(),out));
