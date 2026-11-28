#!/usr/bin/env python3
"""바깥 본 랜딩 빌더: 히어로 A2(분할 그리드) / A3(스크롤 줌) 50:50 A/B → ../../index.html
draft 조각(build.py)을 재사용하고, 경로를 assets/ 로 바꾸고, 신청·측정 스크립트를 붙인다."""
import os, re, shutil
import build as B

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ASSETS = os.path.join(ROOT, "assets")
os.makedirs(ASSETS, exist_ok=True)
for f in ["flammarion.jpg", "hero-paper.mp4", "hero-paper.jpg", "t-alex.jpg", "t-mont.jpg", "t-alad.jpg", "t-trin.jpg", "t-dok.jpg"]:
    shutil.copy(os.path.join(ROOT, "drafts", "img", f), os.path.join(ASSETS, f))
shutil.copy(os.path.join(HERE, "base.css"), os.path.join(ASSETS, "base.css"))

FORM_PROD = """<form class="form signup"><input type="email" name="email" placeholder="이메일 주소" required aria-label="이메일 주소" autocomplete="email"><button type="submit">첫 독자 신청</button></form><p class="done serif" hidden>신청해주셔서 고맙습니다. 첫 편이 준비되면 이 주소로 보내드리겠습니다.</p>"""

def prod(html):
    html = html.replace(B.FORM, FORM_PROD)
    html = html.replace("../img/", "assets/")
    return html

POSTHOG = """<script>
!function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}(p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],u.toString=function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e},u.people.toString=function(){return u.toString(1)+".people (stub)"},o="init capture register register_once unregister identify alias set_config reset people.set people.set_once opt_out_capturing opt_in_capturing has_opted_out_capturing get_distinct_id".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
posthog.init('phc_LxlxkRPR9GLVWjdOY0cStbiQgEOMXT9TuI1itugRnMv',{api_host:'https://us.i.posthog.com',person_profiles:'identified_only',autocapture:false,capture_pageview:false,capture_pageleave:true,disable_session_recording:true,advanced_disable_flags:true});
</script>"""

# 히어로 변형 선택: ?h=a2|a3 고정, 없으면 localStorage, 없으면 50:50
PICK = """<script>(function(){var q=new URLSearchParams(location.search),h=q.get('h');if(h!=='a2'&&h!=='a3'){h=localStorage.getItem('bk_h');if(h!=='a2'&&h!=='a3')h=Math.random()<.5?'a2':'a3';}localStorage.setItem('bk_h',h);document.documentElement.setAttribute('data-hero',h);window.BK_HERO=h;})();</script>
<style>html[data-hero=a2] .h3{display:none}html[data-hero=a3] .h2{display:none}.done{font-size:18px;line-height:1.6;padding:8px 0}</style>"""

TAIL = """<script>(function(){
var h=window.BK_HERO,q=new URLSearchParams(location.search);
var props={app:'bakkat',variant:h,copy:'outside-v1'};if(q.has('qa'))props.qa=true;
try{posthog.register(props);posthog.capture('$pageview');}catch(e){}
/* A2 영상: 선택된 경우에만 로드 */
if(h==='a2'){var v=document.querySelector('.h2 video');if(v){var s=document.createElement('source');s.src='assets/hero-paper.mp4';s.type='video/mp4';v.appendChild(s);v.load();v.play&&v.play().catch(function(){});
var C=""" + B.CAPTIONS + """,a=document.getElementById('capA'),b=document.getElementById('capB'),p=document.getElementById('prog'),cur=-1;(function tick(){var t=v.currentTime,i=0;for(var k=0;k<C.length;k++)if(t>=C[k][0])i=k;if(i!==cur){cur=i;a.textContent=C[i][1];b.textContent=C[i][2];}if(p&&v.duration)p.style.width=(t/v.duration*100)+'%';requestAnimationFrame(tick)})();}}
/* A3 스크롤 줌 */
if(h==='a3'){var S=document.getElementById('h3'),art=document.getElementById('art'),l2=document.getElementById('l2'),box=document.getElementById('box'),hint=document.getElementById('hint');
function f(){var r=S.getBoundingClientRect(),max=S.offsetHeight-innerHeight,p=Math.min(Math.max(-r.top/max,0),1);art.style.transform='scale('+(3.2-2.2*Math.min(p/0.7,1)).toFixed(3)+')';var q=Math.min(Math.max((p-0.2)/0.3,0),1);l2.style.opacity=q;l2.style.transform='translateY('+((1-q)*30)+'px)';var w=Math.min(Math.max((p-0.45)/0.25,0),1);box.style.opacity=w;box.style.transform='translateY('+((1-w)*24)+'px)';box.style.pointerEvents=w>.5?'auto':'none';hint.style.opacity=1-Math.min(p*5,1)}
addEventListener('scroll',f,{passive:true});addEventListener('resize',f);f();}
/* 신청 */
function done(){document.querySelectorAll('.signup').forEach(function(f){f.hidden=true;f.style.display='none';var d=f.nextElementSibling;if(d&&d.classList.contains('done'))d.hidden=false;});document.querySelectorAll('.form-note').forEach(function(n){n.style.display='none'})}
if(localStorage.getItem('bk_signed'))done();
document.querySelectorAll('.signup').forEach(function(f,i){f.addEventListener('submit',function(ev){ev.preventDefault();var em=f.email.value.trim().toLowerCase();if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(em))return;f.querySelector('button').disabled=true;
try{posthog.identify(em,{email:em,bakkat_variant:h,bakkat_signup_at:new Date().toISOString()});posthog.capture('waitlist_signup',{form:(f.closest('section')||{}).className||'',email:em});}catch(e){}
localStorage.setItem('bk_signed','1');done();});});
})();</script>"""

head = B.HEAD.format(title="더 중요한 것은 바깥에 있습니다", css=B.A2_CSS + B.A3_CSS)
head = head.replace('<link href="base.css?v=3" rel="stylesheet">', '<link href="assets/base.css?v=4" rel="stylesheet">')
meta = """<meta name="description" content="당신의 알고리즘은 이미 아는 것만 보여줍니다. 바깥은 매일 아침, 스스로는 고르지 않았을 인문·교양 한 편을 보냅니다.">
<meta property="og:title" content="바깥 — 더 중요한 것은 바깥에 있습니다"><meta property="og:description" content="매일 아침, 관심사 바깥의 인문·교양 한 편. 첫 독자 300명 모집 중."><meta property="og:type" content="website"><meta property="og:image" content="https://hv6kyh.github.io/bakkat/assets/flammarion.jpg">
"""
head = head.replace("<title>", meta + "<title>", 1).replace("바깥 — 더 중요한", "바깥 — 더 중요한")
head = head.replace("</head>", POSTHOG + PICK + "</head>")

a2 = B.A2_HERO.replace('<video autoplay muted loop playsinline poster="../img/hero-paper.jpg"><source src="../img/hero-paper.mp4" type="video/mp4"></video>',
                       '<video muted loop playsinline preload="none" poster="../img/hero-paper.jpg"></video>')
lower = B.LOWER
lower = re.sub(r'<div class="grid-ov">.*?</button>\n', '', lower, flags=re.S)
html = head + B.HDR.format(cls="") + a2 + B.A3_HERO + B.FACTS + lower + TAIL + "</body></html>"
html = prod(html)
open(os.path.join(ROOT, "index.html"), "w").write(html)
print("index.html", len(html))
