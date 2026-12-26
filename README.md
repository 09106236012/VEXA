# VEXA
VEXA Miners - Telegram Mining Game
<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#081426">
<title>VEXA MINERS</title>
<style>
*{box-sizing:border-box}body{margin:0;background:radial-gradient(circle at top,#17345b,#07111f 65%);color:#f4f7fb;font-family:Tahoma,Arial,sans-serif;min-height:100vh;display:flex;justify-content:center}
main{width:min(100%,520px);padding:22px 18px 36px;text-align:center}
h1{margin:12px 0 4px;color:#f5c451;letter-spacing:2px;font-size:32px}
.sub{color:#b9c7d9;margin:0 0 22px}
.panel{background:#10233b;border:1px solid #294563;border-radius:20px;padding:18px;margin:14px 0;box-shadow:0 12px 32px #0005}
.stats{display:flex;justify-content:space-around;gap:10px}
.stat strong{display:block;color:#f5c451;font-size:22px;margin-top:7px}
.mine{width:190px;height:190px;border-radius:50%;margin:22px auto;background:linear-gradient(145deg,#f7d36c,#c98524);border:8px solid #8e5c1e;box-shadow:0 0 35px #e4a83255;display:grid;place-items:center;font-size:82px;cursor:pointer;user-select:none;transition:transform .08s}
.mine:active{transform:scale(.94)}
button{border:0;border-radius:12px;padding:12px 18px;background:#e8b94f;color:#172235;font-weight:bold;font-size:15px;cursor:pointer;margin:5px}
button.secondary{background:#294563;color:#fff}
small{color:#aab8ca;line-height:1.9;display:block}
.progress{height:12px;background:#263b53;border-radius:20px;overflow:hidden;margin:12px 0}
#bar{height:100%;width:0;background:linear-gradient(90deg,#d58b27,#ffe08a)}
</style>
</head>
<body>
<main>
<h1>⛏️ VEXA MINERS</h1>
<p class="sub">ماجراجویی استخراج در ۲۵۰ مرحله</p>
<section class="panel stats">
<div>امتیاز<strong id="score">0</strong></div>
<div>مرحله<strong id="level">1 / 250</strong></div>
<div>قدرت هر ضربه<strong id="power">1</strong></div>
</section>
<section class="panel">
<div id="stageName">معدن شماره ۱</div>
<div class="mine" id="mine" role="button" aria-label="استخراج معدن">⛏️</div>
<div>پیشرفت مرحله</div>
<div class="progress"><div id="bar"></div></div>
<div id="progressText">0 / 25</div>
<button id="upgrade">افزایش قدرت (۵۰ امتیاز)</button>
<button class="secondary" id="reset">شروع دوباره</button>
</section>
<small>این نسخه آزمایشی است. امتیازها فقط داخل همین مرورگر ذخیره می‌شوند و هیچ ارزش پولی یا رمزارزی ندارند. برای نگهداری پیشرفت، از همین مرورگر و دستگاه استفاده کنید.</small>
</main>
<script>
const $=id=>document.getElementById(id);
let data={score:0,level:1,power:1,progress:0};
try{data={...data,...JSON.parse(localStorage.getItem('vexa_demo')||'{}')}}catch(e){}
function save(){localStorage.setItem('vexa_demo',JSON.stringify(data));render()}
function render(){
$('score').textContent=data.score;
$('level').textContent=data.level+' / 250';
$('power').textContent=data.power;
$('stageName').textContent='معدن شماره '+data.level;
const target=25+(data.level-1)*5;
$('progressText').textContent=data.progress+' / '+target;
$('bar').style.width=Math.min(100,data.progress/target*100)+'%';
}
$('mine').addEventListener('click',()=>{
if(data.level>250)return;
data.score+=data.power;data.progress+=data.power;
const target=25+(data.level-1)*5;
if(data.progress>=target){data.progress=0;if(data.level<250)data.level++;else $('stageName').textContent='همه مراحل کامل شد!'}
save();
});
$('upgrade').addEventListener('click',()=>{
if(data.score>=50){data.score-=50;data.power++;save()}
else alert('برای افزایش قدرت به ۵۰ امتیاز نیاز داری.');
});
$('reset').addEventListener('click',()=>{
if(confirm('تمام پیشرفت آزمایشی پاک شود؟')){data={score:0,level:1,power:1,progress:0};save()}
});
render();
</script>
</body>
</html>
