#!/usr/bin/env python3
"""바깥 랜딩 v2 시안 빌더: 공통 섹션 + 히어로 3종 → a1/a2/a3.html"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

HEAD = """<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>바깥 — {title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hahmlet:wght@300;400;600;800&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css" rel="stylesheet">
<link href="base.css?v=3" rel="stylesheet">
<style>{css}</style></head><body>
"""

HDR = """<header class="hdr {cls}"><div class="wrap g">
<a class="logo" href="#">바깥</a>
<nav><a href="#today">오늘의 한 편</a><a href="#week">이번 주</a><a href="#how">원칙</a></nav>
<a class="cta" href="#join">첫 독자 신청</a></div></header>
"""

FORM = """<form class="form" onsubmit="event.preventDefault();this.outerHTML='<p class=serif style=font-size:18px>신청해주셔서 고맙습니다. 첫 편은 이 주소로 갑니다.</p>'"><input type="email" placeholder="이메일 주소" required aria-label="이메일 주소"><button>첫 독자 신청</button></form>"""

FACTS = """<section class="facts"><div class="wrap g">
<div class="c3"><span class="mono k">발송</span><b>매일 아침 7:30</b></div>
<div class="c3"><span class="mono k">분량</span><b>하루 한 편, 3분</b></div>
<div class="c3"><span class="mono k">분야</span><b>요일마다 7개 분야</b></div>
<div class="c3"><span class="mono k">모집</span><b>첫 독자 300명</b></div>
</div></section>
"""

LOWER = """<section class="sec" id="today"><div class="wrap g">
<div class="sec-label"><span class="num">01</span><span class="mono k">오늘의 한 편</span></div>
<div class="sec-body"><div class="today">
<div class="txt">
<div class="meta"><span class="mono">수 · 역사</span><span class="mono k">약 3분</span></div>
<h3>알렉산드리아 도서관이 사라진 방식</h3>
<p class="first">흔히 알렉산드리아 도서관은 큰 화재 한 번에 사라졌다고 알려져 있습니다. 하지만 기록이 보여주는 것은 수백 년에 걸친 쇠퇴입니다.</p>
<p>기원전 145년 프톨레마이오스 8세가 지식인들을 추방했고, 도서관장 아리스타르코스도 이때 망명했습니다. 학자와 재정이 빠져나갔고, 기원전 48년 카이사르의 전쟁 때 일부가 불탔습니다. 그 뒤로도 혼란 속에서 천천히 잊혔습니다.</p>
<p class="close">지식은 극적인 사건보다, 관심과 지원이 끊길 때 더 조용히 사라집니다.</p>
<p class="mono k src">출처 — World History Encyclopedia · Wikipedia, Library of Alexandria</p>
</div>
<figure><img src="../img/t-alex.jpg" alt="고대 알렉산드리아 도서관을 상상해 그린 19세기 판화" loading="lazy"><figcaption class="mono k"><span>O. 폰 코르벤, 19세기 상상도</span><span>퍼블릭 도메인</span></figcaption></figure>
</div></div></div></section>

<section class="sec" id="week"><div class="wrap g">
<div class="sec-label"><span class="num">02</span><span class="mono k">이번 주 차례</span></div>
<div class="sec-body">
<h2>요일마다 분야가 바뀝니다.<br>무엇이 올지는 열어봐야 압니다.</h2>
<div class="rail">
<a class="card"><div class="ph"><div class="type compass"><span>북</span><span>동</span><span>서</span><span>남</span></div></div><div class="row mono"><span>월 · 언어학</span><span class="k">01</span></div><h4>왼쪽과 오른쪽이 없는 언어</h4></a>
<a class="card"><div class="ph"><img src="../img/t-mont.jpg" alt="몽테뉴 초상" loading="lazy"></div><div class="row mono"><span>화 · 철학</span><span class="k">02</span></div><h4>몽테뉴와 '에세이'라는 말</h4></a>
<a class="card"><div class="ph"><img src="../img/t-alex.jpg" alt="알렉산드리아 도서관 상상도" loading="lazy"></div><div class="row mono"><span>수 · 역사</span><span class="k">03</span></div><h4>알렉산드리아 도서관이 사라진 방식</h4></a>
<a class="card"><div class="ph"><img src="../img/t-alad.jpg" alt="알라딘 삽화" loading="lazy"></div><div class="row mono"><span>목 · 문학</span><span class="k">04</span></div><h4>알라딘은 『천일야화』에 없었다</h4></a>
<a class="card"><div class="ph"><div class="type clock">12:00<br>12:00<small>1883. 11. 18 — 정오가 두 번</small></div></div><div class="row mono"><span>금 · 사회</span><span class="k">05</span></div><h4>시간대를 만든 건 철도회사였다</h4></a>
<a class="card"><div class="ph"><img src="../img/t-trin.jpg" alt="마사초, 성삼위일체" loading="lazy"></div><div class="row mono"><span>토 · 미술</span><span class="k">06</span></div><h4>원근법은 하나의 실험에서 시작됐다</h4></a>
<a class="card"><div class="ph"><img src="../img/t-dok.jpg" alt="독서당계회도" loading="lazy"></div><div class="row mono"><span>일 · 한국사</span><span class="k">07</span></div><h4>세종이 신하들에게 준 독서 휴가</h4></a>
</div></div></div></section>

<section class="sec" id="how"><div class="wrap g">
<div class="sec-label"><span class="num">03</span><span class="mono k">바깥의 원칙</span></div>
<div class="sec-body"><div class="prin">
<div><span class="mono k">고르지 않습니다</span><h3>관심사를 묻지 않습니다</h3><p>알고리즘은 이미 아는 것을 더 보여줍니다. 바깥은 스스로는 찾아보지 않았을 분야에서 한 편을 가져옵니다.</p></div>
<div><span class="mono k">두 번 확인합니다</span><h3>출처 두 곳, 흔한 것은 제외</h3><p>모든 글은 믿을 만한 출처 두 곳에서 확인한 뒤에 보냅니다. 뻔한 상식이나 어디서나 보는 뉴스는 보내지 않습니다.</p></div>
<div><span class="mono k">3분이면 끝납니다</span><h3>피드도 광고도 없습니다</h3><p>하루 한 편, 다 읽으면 그걸로 끝입니다. 오래 붙잡아 두려는 장치는 넣지 않습니다.</p></div>
</div></div></div></section>

<section class="close-band on-dark" id="join"><div class="wrap g">
<h2>더 중요한 것은<br>바깥에 있습니다.</h2>
<div class="r">""" + FORM + """<span class="mono">첫 독자 300명 · 광고 없음 · 언제든 해지</span></div>
</div></section>
<footer class="ft"><div class="wrap g"><span class="l mono">바깥 · 2026</span><span class="r mono">이미지: 퍼블릭 도메인 / 공공누리 제1유형 · 이메일은 글 발송에만 사용합니다</span></div></footer>
<div class="grid-ov"><div class="wrap"><div class="g"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div></div>
<button class="grid-btn" onclick="document.body.classList.toggle('show-grid')">그리드 보기</button>
"""

CAPTIONS = """[[0,'플라마리옹 판화, 1888','하늘의 끝, 그 바깥을 들여다보는 사람'],[4.3,'알렉산드리아 도서관 상상도, 19세기','수 · 역사'],[7.1,'몽테뉴 초상, 1578년경','화 · 철학'],[9.9,'마사초, 성삼위일체, 1425–28','토 · 미술'],[12.7,'독서당계회도, 조선 16세기','일 · 한국사'],[15.5,'알라딘 삽화','목 · 문학']]"""

# ---------- A1: 풀블리드 영상 ----------
A1_CSS = """
.h1{position:relative;height:100svh;min-height:640px;color:var(--paper);overflow:hidden;background:#0d0d0b}
.h1 video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.h1::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,13,11,.6) 0%,rgba(13,13,11,.25) 25%,rgba(13,13,11,.35) 50%,rgba(13,13,11,.92) 82%,rgba(13,13,11,.96) 100%)}
.h1 .in{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:var(--s5)}
.h1 .g{align-items:end;row-gap:var(--s4)}
.h1 h1{grid-column:1/9;font-family:var(--serif);font-weight:600;font-size:clamp(46px,7.4vw,124px);line-height:1.06;letter-spacing:-.035em}
.h1 .side{grid-column:9/13;display:flex;flex-direction:column;gap:20px;padding-bottom:10px}
.h1 .side p{font-family:var(--serif);font-weight:300;font-size:18px;line-height:1.75;color:rgba(251,250,246,.86)}
.h1 .cap{position:absolute;z-index:2;top:84px;right:var(--margin);text-align:right;display:flex;flex-direction:column;gap:4px;color:rgba(251,250,246,.8);transition:opacity .4s}
@media (max-width:900px){.h1 h1,.h1 .side{grid-column:1/5}.h1 h1{font-size:clamp(42px,12vw,64px)}.h1 .cap{top:72px}}
"""
A1_HERO = """<section class="h1 on-dark">
<video autoplay muted loop playsinline poster="../img/hero-dark.jpg"><source src="../img/hero-dark.mp4" type="video/mp4"></video>
<div class="cap mono"><span id="capA"></span><span id="capB" style="opacity:.6"></span></div>
<div class="in"><div class="wrap g">
<h1>더 중요한 것은<br>바깥에 있습니다.</h1>
<div class="side"><p>당신의 알고리즘은 이미 아는 것만 더 보여줍니다. 바깥은 매일 아침, 스스로는 고르지 않았을 인문·교양 한 편을 보냅니다.</p>""" + FORM + """<span class="mono" style="color:rgba(251,250,246,.6)">첫 독자 300명 · 광고 없음</span></div>
</div></div></section>
"""

# ---------- A2: 분할 그리드 + 액자 영상 ----------
A2_CSS = """
.h2{border-bottom:1px solid var(--ink)}
.h2 .g{min-height:calc(100svh - 61px);align-items:stretch}
.h2 .copy{grid-column:1/7;display:flex;flex-direction:column;justify-content:space-between;padding:var(--s5) 0 var(--s5);border-right:1px solid var(--ink);padding-right:var(--gutter)}
.h2 .eyebrow{display:flex;justify-content:space-between}
.h2 h1{font-family:var(--serif);font-weight:600;font-size:clamp(44px,6.2vw,104px);line-height:1.08;letter-spacing:-.035em;margin:var(--s5) 0}
.h2 h1 em{font-style:normal;color:var(--red)}
.h2 .dek{font-family:var(--serif);font-weight:300;font-size:19px;line-height:1.75;color:var(--ink-2);max-width:30em;margin-bottom:var(--s4)}
.h2 .media{grid-column:7/13;padding:var(--s4) 0 var(--s4) 0;display:flex;flex-direction:column;gap:14px}
.h2 .frame{position:relative;flex:1;min-height:420px;overflow:hidden;background:var(--paper-2)}
.h2 video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.h2 .capbar{display:flex;justify-content:space-between;gap:12px;border-top:1px solid var(--ink);padding-top:10px}
.h2 .prog{height:2px;background:var(--hair);position:relative;overflow:hidden}
.h2 .prog i{position:absolute;inset:0 auto 0 0;width:0;background:var(--ink)}
@media (max-width:900px){.h2 .g{min-height:0}.h2 .copy{grid-column:1/5;border-right:0;padding:var(--s4) 0 var(--s4)}.h2 h1{margin:var(--s4) 0}.h2 .media{grid-column:1/5;order:-1;padding:var(--s3) 0 0}.h2 .frame{min-height:0;aspect-ratio:4/3;flex:none}.h2 .dek{font-size:17px}}
"""
A2_HERO = """<section class="h2"><div class="wrap g">
<div class="copy">
<div class="eyebrow mono"><span>No. 001</span><span class="k">하루 한 편, 관심사 바깥의 교양</span></div>
<div><h1>더 중요한 것은<br><em>바깥</em>에<br>있습니다.</h1>
<p class="dek">당신의 알고리즘은 이미 아는 것만 더 보여줍니다. 바깥은 매일 아침, 스스로는 고르지 않았을 인문·교양 한 편을 보냅니다.</p>
""" + FORM + """<p class="mono k form-note">첫 독자 300명 · 광고 없음 · 언제든 해지</p></div>
</div>
<div class="media"><div class="frame"><video autoplay muted loop playsinline poster="../img/hero-paper.jpg"><source src="../img/hero-paper.mp4" type="video/mp4"></video></div>
<div class="prog"><i id="prog"></i></div>
<div class="capbar mono"><span id="capA"></span><span id="capB" class="k"></span></div></div>
</div></section>
"""

# ---------- A3: 스크롤 줌 ----------
A3_CSS = """
.h3{position:relative;height:250svh;background:var(--paper)}
.h3 .stick{position:sticky;top:0;height:100svh;overflow:hidden}
.h3 .art{position:absolute;inset:0;background:url(../img/flammarion.jpg) 20% 60%/cover no-repeat;transform-origin:18% 64%;will-change:transform;filter:contrast(1.08)}
.h3 .veil{position:absolute;inset:0;background:linear-gradient(270deg,rgba(251,250,246,.97) 0%,rgba(251,250,246,.93) 34%,rgba(251,250,246,.55) 50%,rgba(251,250,246,0) 66%)}
.h3 .in{position:relative;z-index:2;height:100%;display:flex;align-items:center}
.h3 .col{grid-column:7/13;display:flex;flex-direction:column;gap:var(--s4)}
.h3 h1{font-family:var(--serif);font-weight:600;font-size:clamp(46px,6.4vw,112px);line-height:1.08;letter-spacing:-.04em}
.h3 h1 span{display:block}
.h3 #l2{color:var(--red)}
.h3 .box{display:flex;flex-direction:column;gap:16px;max-width:520px}
.h3 .box p{font-family:var(--serif);font-weight:300;font-size:18px;line-height:1.75;color:var(--ink-2)}
.h3 .cap{position:absolute;z-index:2;left:var(--margin);bottom:24px;background:var(--paper);padding:4px 8px}
.h3 .hint{position:absolute;z-index:2;right:var(--margin);bottom:24px}
@media (max-width:900px){.h3 .art{inset:0 0 44% 0;background-position:8% 88%;transform-origin:22% 80%}.h3 .veil{background:linear-gradient(0deg,rgba(251,250,246,1) 0%,rgba(251,250,246,1) 44%,rgba(251,250,246,0) 52%)}.h3 .in{align-items:flex-end;padding-bottom:var(--s5)}.h3 .col{grid-column:1/5;gap:var(--s3)}.h3 h1{font-size:clamp(40px,11.5vw,60px)}.h3 .box p{font-size:16px}.h3 .cap{display:none}}
"""
A3_HERO = """<section class="h3" id="h3"><div class="stick">
<div class="art" id="art"></div><div class="veil"></div>
<div class="in"><div class="wrap g"><div class="col">
<h1><span id="l1">더 중요한 것은</span><span id="l2">바깥에 있습니다.</span></h1>
<div class="box" id="box"><p>당신의 알고리즘은 이미 아는 것만 더 보여줍니다. 바깥은 매일 아침, 스스로는 고르지 않았을 인문·교양 한 편을 보냅니다.</p>""" + FORM + """<span class="mono k">첫 독자 300명 · 광고 없음</span></div>
</div></div></div>
<span class="cap mono k">플라마리옹 판화, 1888 — 하늘의 끝, 그 바깥</span>
<span class="hint mono k" id="hint">아래로 스크롤</span>
</div></section>
"""

CAP_JS = """<script>(function(){var C=""" + CAPTIONS + """;var v=document.querySelector('video');if(!v)return;var a=document.getElementById('capA'),b=document.getElementById('capB'),p=document.getElementById('prog');var cur=-1;function tick(){var t=v.currentTime,i=0;for(var k=0;k<C.length;k++)if(t>=C[k][0])i=k;if(i!==cur){cur=i;a.textContent=C[i][1];b.textContent=C[i][2];}if(p&&v.duration)p.style.width=(t/v.duration*100)+'%';requestAnimationFrame(tick)}tick();})();</script>"""

A3_JS = """<script>(function(){var s=document.getElementById('h3'),art=document.getElementById('art'),l1=document.getElementById('l1'),l2=document.getElementById('l2'),box=document.getElementById('box'),hint=document.getElementById('hint');
function f(){var r=s.getBoundingClientRect(),max=s.offsetHeight-innerHeight,p=Math.min(Math.max(-r.top/max,0),1);var z=3.2-2.2*Math.min(p/0.7,1);art.style.transform='scale('+z.toFixed(3)+')';
l1.style.opacity=1;var q=Math.min(Math.max((p-0.2)/0.3,0),1);l2.style.opacity=q;l2.style.transform='translateY('+((1-q)*30)+'px)';var w=Math.min(Math.max((p-0.45)/0.25,0),1);box.style.opacity=w;box.style.transform='translateY('+((1-w)*24)+'px)';box.style.pointerEvents=w>.5?'auto':'none';hint.style.opacity=1-Math.min(p*5,1)}
addEventListener('scroll',f,{passive:true});addEventListener('resize',f);f();})();</script>"""

def page(fname, title, css, hero, hdr_cls="", js="", facts=True):
    html = HEAD.format(title=title, css=css)
    if hdr_cls == "dark":
        html += hero.replace('<section class="h1 on-dark">', '<section class="h1 on-dark">' + HDR.format(cls="dark"), 1)
    else:
        html += HDR.format(cls=hdr_cls) + hero
    if facts: html += FACTS
    html += LOWER + js + "</body></html>"
    open(os.path.join(HERE, fname), "w").write(html)

if __name__=="__main__":
  page("a1-film.html", "시안 A1 · 풀블리드 영상", A1_CSS, A1_HERO, hdr_cls="dark", js=CAP_JS)
  page("a2-frame.html", "시안 A2 · 분할 그리드", A2_CSS, A2_HERO, js=CAP_JS)
  page("a3-zoom.html", "시안 A3 · 스크롤 줌", A3_CSS, A3_HERO, js=A3_JS)
  print("built")
