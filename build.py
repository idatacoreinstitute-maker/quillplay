#!/usr/bin/env python3
"""Build QuillPlay: a free static mini-games + useful-tools platform.

No backend, no accounts, no trackers, no external assets. Scores and streaks
live in the visitor's own browser (localStorage). Image resizing happens
locally on the visitor's device. Ad slots are house promos for now; replace
them only after a parent-owned ad account is approved and privacy/consent
copy is updated.
"""
import hashlib
import html
import json
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
SITE = os.environ.get("SITE_URL", "https://quillplay.vercel.app").rstrip("/")
BRAND = "QuillPlay"
TAGLINE = "Free mini games & useful tools. No sign-up. Just tap and play."

ITEMS = [
    dict(slug="reaction-time-test", kind="Game", icon="⚡", color="coral",
         name="Reaction Time Test", short="How fast are you, really?",
         title="Reaction Time Test — How Fast Are You? Free, No Sign-Up | QuillPlay",
         desc="Take a free reaction time test in milliseconds. Wait for green, tap fast, beat your best score, and challenge a friend — no sign-up, works on phone and PC.",
         keywords="reaction time test, reaction test milliseconds, how fast am i, reflex test"),
    dict(slug="aim-trainer", kind="Game", icon="🎯", color="teal",
         name="Aim Trainer", short="30 seconds. Hit every target.",
         title="Aim Trainer — 30-Second Click Accuracy Game, Free | QuillPlay",
         desc="Train your aim in a free 30-second browser game. Hit as many targets as you can, track accuracy, beat your best score, and share the challenge.",
         keywords="aim trainer, click accuracy game, aim test, target practice game"),
    dict(slug="typing-speed-test", kind="Game", icon="⌨️", color="purple",
         name="Typing Speed Test", short="Find your real words per minute.",
         title="Typing Speed Test — Check Your WPM Free, No Sign-Up | QuillPlay",
         desc="Measure your typing speed in words per minute with a free browser typing test. See accuracy, beat your best WPM, and challenge a friend.",
         keywords="typing speed test, wpm test, typing test, words per minute"),
    dict(slug="memory-sequence-game", kind="Game", icon="🧠", color="amber",
         name="Memory Sequence Game", short="Watch. Remember. Repeat. Level up.",
         title="Memory Sequence Game — How Many Levels Can You Beat? | QuillPlay",
         desc="Play a free memory sequence game in your browser. Watch the pattern, repeat it from memory, climb levels, and beat your best score.",
         keywords="memory sequence game, memory game, simon game, brain training game"),
    dict(slug="face-stretcher", kind="Tool", icon="🤪", color="lime",
         name="Face Stretcher", short="Stretch, bloat, pinch & swirl any photo.",
         title="Face Stretcher — Stretch, Bloat, Pinch & Swirl Photos Free | QuillPlay",
         desc="Warp any photo free in your browser: stretch a forced smile, bloat the lips, pinch, and swirl. No upload, no sign-up — download your monster as a PNG.",
         keywords="face stretcher, face warp, stretch photo online, bloat pinch swirl, funny face maker, liquify photo free"),
    dict(slug="fullscreen-countdown-timer", kind="Tool", icon="⏱️", color="blue",
         name="Fullscreen Countdown Timer", short="Big, clear, classroom-friendly timer.",
         title="Fullscreen Countdown Timer — Free Online Timer With Sound | QuillPlay",
         desc="Use a free fullscreen countdown timer with presets, custom minutes and seconds, pause, and a finish sound. Great for study, games, cooking, and classrooms.",
         keywords="fullscreen countdown timer, online timer, classroom timer, countdown clock"),
    dict(slug="image-resizer-no-upload", kind="Tool", icon="🖼️", color="pink",
         name="Image Resizer (No Upload)", short="Resize images privately on your device.",
         title="Image Resizer — Resize Photos Free With No Upload | QuillPlay",
         desc="Resize an image free in your browser with no upload. Your photo stays on your device. Set width and height, choose PNG, JPEG, or WebP, and download.",
         keywords="image resizer, resize image no upload, photo resizer, image size changer"),
    dict(slug="word-counter", kind="Tool", icon="🔤", color="green",
         name="Word Counter", short="Words, characters, and reading time.",
         title="Word Counter — Count Words & Characters Free Online | QuillPlay",
         desc="Count words, characters, sentences, and reading time free in your browser. Paste or type text — nothing is uploaded or saved on a server.",
         keywords="word counter, character counter, count words online, reading time calculator"),
]
BY_SLUG = {i["slug"]: i for i in ITEMS}

CSS = r"""
:root{color-scheme:light;--ink:#17203a;--muted:#5b6478;--bg:#fffaf2;--card:#fff;--line:#eadfce;
--coral:#ff6b5e;--teal:#0db5a6;--purple:#7c5cff;--amber:#f5a623;--blue:#2f80ed;
--pink:#ef5da8;--green:#35b558;--lime:#84cc16;--shadow:0 10px 30px rgba(23,32,58,.10);--r:22px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
html{background:#fffaf2}
body{margin:0;font-family:ui-rounded,system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
color:var(--ink);background:#fffaf2;line-height:1.55}
a{color:inherit}.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;background:#fff;padding:8px 14px;border-radius:10px;z-index:50}
header{position:sticky;top:0;z-index:20;background:rgba(255,250,242,.88);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;gap:18px;padding:14px 0}
.logo{display:flex;align-items:center;gap:10px;font-weight:900;font-size:1.35rem;text-decoration:none;letter-spacing:-.02em}
.logo-mark{width:40px;height:40px;border-radius:13px;background:linear-gradient(135deg,var(--coral),var(--amber));
display:grid;place-items:center;color:#fff;font-size:1.25rem;box-shadow:var(--shadow)}
.nav nav{margin-left:auto;display:flex;gap:6px;flex-wrap:wrap}
.nav nav a{text-decoration:none;font-weight:700;padding:8px 13px;border-radius:999px}
.nav nav a:hover{background:#fff;box-shadow:var(--shadow)}
.hero{padding:44px 22px 30px;text-align:center;background:#fffaf2;color:#17203a;border:1px solid var(--line);border-radius:28px;margin-top:22px}
.hero h1{font-size:clamp(2.2rem,6vw,4rem);line-height:1.05;margin:.1em 0 .25em;letter-spacing:-.03em}
.hero h1 .pop{background:linear-gradient(90deg,var(--coral),var(--purple));-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p{font-size:clamp(1.05rem,2.4vw,1.3rem);color:var(--muted);max-width:680px;margin:0 auto}
.pills{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:20px 0 0}
.pill{background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 14px;font-weight:700;font-size:.92rem}
.daily{margin:34px auto 6px;max-width:760px;background:linear-gradient(135deg,#17203a,#3b2d7a);color:#fff;
border-radius:26px;padding:24px 26px;display:flex;gap:18px;align-items:center;text-align:left;box-shadow:var(--shadow);flex-wrap:wrap}
.daily .big{font-size:2.6rem}.daily h2{margin:0 0 4px;font-size:1.35rem}.daily p{margin:0;color:#cfd6ff}
.daily a{margin-left:auto;background:#ffd166;color:#17203a;font-weight:900;text-decoration:none;
padding:13px 22px;border-radius:999px}
section{padding:30px 0}h2.sec{font-size:clamp(1.6rem,3.6vw,2.2rem);letter-spacing:-.02em;margin:0 0 6px}
.sub{color:var(--muted);margin:0 0 22px;max-width:720px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:22px;text-decoration:none;
box-shadow:0 4px 16px rgba(23,32,58,.05);transition:transform .15s,box-shadow .15s;display:block}
.card:hover{transform:translateY(-4px);box-shadow:var(--shadow)}
.card .icon{width:58px;height:58px;border-radius:17px;display:grid;place-items:center;font-size:1.8rem;margin-bottom:14px}
.card h3{margin:0 0 4px;font-size:1.18rem}.card p{margin:0;color:var(--muted)}
.card .meta{margin-top:14px;display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:.9rem}
.kind{text-transform:uppercase;letter-spacing:.08em;font-size:.72rem;color:var(--muted)}
.best{color:var(--teal)}
.c-coral{background:#ffe4e0}.c-teal{background:#d5f4f0}.c-purple{background:#e7e1ff}.c-amber{background:#ffefcf}
.c-blue{background:#dbeafe}.c-pink{background:#ffe0f0}.c-green{background:#dcf5e3}.c-lime{background:#ecfccb}
.house{margin:8px 0;background:#fff;border:2px dashed #e6cf9f;border-radius:var(--r);padding:20px 24px;
display:flex;gap:16px;align-items:center;flex-wrap:wrap}
.house strong{font-size:1.1rem}.house p{margin:2px 0;color:var(--muted)}
.house a{margin-left:auto;font-weight:900;background:var(--ink);color:#fff;text-decoration:none;padding:11px 20px;border-radius:999px}
.why{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px}
.why div{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:22px}
.why h3{margin:0 0 6px}.why p{margin:0;color:var(--muted)}
footer{border-top:1px solid var(--line);margin-top:40px;padding:30px 0 44px;color:var(--muted)}
footer .cols{display:flex;gap:22px;flex-wrap:wrap;align-items:center}
footer nav{margin-left:auto;display:flex;gap:16px;flex-wrap:wrap}footer a{font-weight:700;text-decoration:none}
.crumbs{padding:22px 0 0;color:var(--muted);font-size:.94rem}.crumbs a{font-weight:700;text-decoration:none}
.page-head{padding:20px 22px;background:#fffaf2;color:#17203a;border:1px solid var(--line);border-radius:24px;margin-top:14px}.page-head h1{font-size:clamp(2rem,5vw,3.1rem);letter-spacing:-.03em;line-height:1.08;margin:.15em 0}
.page-head p{color:#5b6478;font-size:1.12rem;max-width:760px;margin:0}
.stage{background:#fff;border:1px solid var(--line);border-radius:28px;box-shadow:var(--shadow);
padding:22px;margin:24px 0}
.stats{display:flex;gap:12px;flex-wrap:wrap;margin:0 0 16px}
.stat{background:var(--bg);border:1px solid var(--line);border-radius:16px;padding:10px 16px;min-width:118px}
.stat b{display:block;font-size:1.35rem;line-height:1.15}.stat span{color:var(--muted);font-size:.85rem;font-weight:700}
.btn{appearance:none;border:0;cursor:pointer;font:inherit;font-weight:900;border-radius:999px;
padding:13px 24px;background:var(--ink);color:#fff;text-decoration:none;display:inline-block}
.btn:hover{filter:brightness(1.15)}.btn.alt{background:#fff;color:var(--ink);border:2px solid var(--ink)}
.btn:disabled{opacity:.45;cursor:not-allowed}
.row{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-top:16px}
.prose{max-width:820px}.prose h2{font-size:1.55rem;letter-spacing:-.02em;margin:34px 0 8px}
.prose p,.prose li{color:#333c55}.prose table{border-collapse:collapse;width:100%;background:#fff;border-radius:14px;overflow:hidden}
.prose th,.prose td{border:1px solid var(--line);padding:10px 14px;text-align:left}.prose th{background:#fff3df}
details{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 18px;margin:10px 0}
summary{font-weight:800;cursor:pointer}
.related{margin-top:36px}
#toast{position:fixed;left:50%;bottom:24px;transform:translate(-50%,80px);background:var(--ink);color:#fff;
padding:12px 22px;border-radius:999px;font-weight:800;transition:transform .25s;z-index:60;box-shadow:var(--shadow)}
#toast.show{transform:translate(-50%,0)}
input,select,textarea{font:inherit;color:var(--ink)}
.field{display:flex;flex-direction:column;gap:6px;font-weight:800;font-size:.92rem}
.field input,.field select{padding:11px 14px;border:2px solid var(--line);border-radius:14px;background:#fff;min-width:120px}
:focus-visible{outline:3px solid var(--purple);outline-offset:2px}
/* reaction */
#reactPanel{width:100%;min-height:320px;border:0;border-radius:22px;cursor:pointer;font:inherit;
background:linear-gradient(135deg,#2f80ed,#7c5cff);color:#fff;padding:30px;text-align:center}
#reactPanel .big{font-size:clamp(1.8rem,5vw,2.8rem);font-weight:900;display:block}
#reactPanel.wait{background:linear-gradient(135deg,#e5484d,#ff6b5e)}
#reactPanel.go{background:linear-gradient(135deg,#12b76a,#0db5a6)}
#reactPanel.done{background:linear-gradient(135deg,#17203a,#3b2d7a)}
/* aim */
#arena{position:relative;height:380px;border-radius:22px;overflow:hidden;cursor:crosshair;
background:radial-gradient(circle at 50% 40%,#24305c,#131a33)}
#target{position:absolute;width:64px;height:64px;border-radius:50%;border:0;cursor:pointer;
background:radial-gradient(circle,#fff 0 18%,#ff6b5e 19% 42%,#fff 43% 62%,#ff6b5e 63% 100%);
transform:translate(-50%,-50%);display:none;box-shadow:0 6px 20px rgba(0,0,0,.4)}
/* typing */
#sentence{font-size:1.35rem;line-height:1.7;background:var(--bg);border:1px solid var(--line);
border-radius:18px;padding:20px;user-select:none}
#sentence .ok{color:var(--green)}#sentence .bad{color:#e5484d;background:#ffe4e0;border-radius:4px}
#typeBox{width:100%;margin-top:14px;padding:16px;border:2px solid var(--line);border-radius:18px;min-height:96px;resize:vertical}
/* memory */
.pads{display:grid;grid-template-columns:repeat(2,minmax(120px,190px));gap:16px;justify-content:center;padding:10px 0}
.pad{height:150px;border:0;border-radius:24px;cursor:pointer;opacity:.55;transition:opacity .12s,transform .12s}
.pad.lit{opacity:1;transform:scale(1.04)}
.pad[data-pad="0"]{background:#ff6b5e}.pad[data-pad="1"]{background:#0db5a6}
.pad[data-pad="2"]{background:#f5a623}.pad[data-pad="3"]{background:#7c5cff}
#memMsg{text-align:center;font-weight:900;font-size:1.2rem;min-height:1.6em}
/* timer */
#timerStage{text-align:center;padding:34px 18px;border-radius:22px;background:linear-gradient(135deg,#17203a,#24305c);color:#fff}
#clock{font-size:clamp(4rem,16vw,9rem);font-weight:900;letter-spacing:-.03em;line-height:1;font-variant-numeric:tabular-nums}
#timerBar{height:12px;background:rgba(255,255,255,.18);border-radius:999px;overflow:hidden;margin:22px auto 4px;max-width:640px}
#timerFill{height:100%;width:100%;background:linear-gradient(90deg,#0db5a6,#ffd166);border-radius:999px}
#timerStage:fullscreen{display:flex;flex-direction:column;justify-content:center;border-radius:0}
/* image + word tools */
.drop{border:2.5px dashed #d9c39a;border-radius:22px;padding:34px 20px;text-align:center;background:var(--bg);cursor:pointer}
.drop.over{border-color:var(--teal);background:#eafffb}
#preview{max-width:100%;max-height:360px;border-radius:16px;display:none;margin:16px auto}
#wordBox{width:100%;min-height:220px;padding:18px;border:2px solid var(--line);border-radius:18px;resize:vertical}
/* face stretcher */
.sample-row{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:0 0 14px}
.sample-btn{appearance:none;border:2px solid var(--line);background:#fff;font:inherit;font-weight:900;
border-radius:16px;padding:10px 16px;cursor:pointer}
.sample-btn[aria-pressed="true"]{border-color:var(--teal);background:#eafffb;box-shadow:var(--shadow)}
.warp-wrap{position:relative;margin:0 auto;max-width:640px}
#warpCanvas{display:block;width:100%;height:auto;border-radius:20px;background:#e8f4ff;
touch-action:none;user-select:none;-webkit-user-select:none;cursor:crosshair;box-shadow:var(--shadow)}
#brushRing{position:absolute;border:2.5px solid rgba(255,255,255,.95);outline:2px solid rgba(23,32,58,.55);
border-radius:50%;pointer-events:none;display:none;transform:translate(-50%,-50%)}
.warp-modes{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:16px auto 0;max-width:640px}
.warp-mode{appearance:none;border:2px solid var(--line);background:#fff;font:inherit;font-weight:900;
border-radius:18px;padding:14px 6px 11px;cursor:pointer;color:var(--muted)}
.warp-mode .mi{display:block;font-size:1.55rem;line-height:1.15}
.warp-mode[aria-pressed="true"]{border-color:var(--teal);background:#eafffb;color:#078a7d;box-shadow:var(--shadow)}
.warp-controls{display:flex;gap:18px;flex-wrap:wrap;justify-content:center;margin:16px auto 0;max-width:640px}
.warp-controls .field{flex:1 1 200px}
.warp-controls input[type=range]{width:100%;accent-color:var(--teal)}
#warpStatus{text-align:center;color:var(--muted);font-weight:800;margin:14px 0 0;min-height:1.5em}
@media(max-width:640px){.daily a,.house a{margin-left:0}.stage{padding:16px}#arena{height:320px}.pad{height:120px}
.warp-mode{font-size:.92rem;padding:11px 2px 9px}
.nav{gap:8px;padding:10px 0}.logo{font-size:1.15rem}.logo-mark{width:34px;height:34px}
.nav nav{gap:2px}.nav nav a{padding:7px 9px;font-size:.95rem}
.page-head h1{font-size:1.95rem}.page-head p{font-size:1rem}.stage{margin:16px 0}}

@media(prefers-color-scheme:dark){
:root{color-scheme:dark;--ink:#f4f1ea;--muted:#b8bdd0;--bg:#12131c;--card:#1d1f2b;--line:#34374a;
--shadow:0 10px 30px rgba(0,0,0,.45)}
html{background:#12131c}body{background:#12131c}
.hero,.page-head{background:#1d1f2b;color:#f4f1ea}
.hero p,.page-head p{color:#b8bdd0}
header{background:rgba(18,19,28,.9)}
.nav nav a:hover,.pill,.house,.why div,.stage,details,.sample-btn,.warp-mode{background:#1d1f2b}
.prose p,.prose li{color:#d8dbe8}.prose table{background:#1d1f2b}.prose th{background:#2a2417}
.field input,.field select,#typeBox,#wordBox{background:#171923;color:var(--ink)}
.btn.alt{background:#1d1f2b;color:var(--ink);border-color:var(--ink)}
.stat,.drop,#sentence{background:#171923}
.warp-mode[aria-pressed="true"],.sample-btn[aria-pressed="true"]{background:#0d2f2c;color:#5eead4}
.skip:focus{background:#1d1f2b}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

SITE_JS = r"""
(function(){
  var y=document.getElementById('year'); if(y) y.textContent=new Date().getFullYear();
  function toast(msg){var t=document.getElementById('toast');if(!t)return;t.textContent=msg;
    t.classList.add('show');setTimeout(function(){t.classList.remove('show')},2600);}
  window.qpToast=toast;
  window.qpShare=function(text){
    var url=location.href;
    if(navigator.share){navigator.share({title:document.title,text:text,url:url}).catch(function(){});}
    else if(navigator.clipboard){navigator.clipboard.writeText(text+' '+url).then(function(){toast('Challenge copied — send it to a friend!')});}
    else toast(text);
  };
  document.querySelectorAll('[data-share]').forEach(function(b){
    b.addEventListener('click',function(){window.qpShare(b.getAttribute('data-share'));});
  });
  // visit streak (this browser only)
  try{
    var today=new Date(); var key=today.getFullYear()+'-'+(today.getMonth()+1)+'-'+today.getDate();
    var last=localStorage.getItem('qp_last_visit'), streak=parseInt(localStorage.getItem('qp_streak')||'0',10);
    if(last!==key){
      var yest=new Date(today-864e5);
      var ykey=yest.getFullYear()+'-'+(yest.getMonth()+1)+'-'+yest.getDate();
      streak=(last===ykey)?streak+1:1;
      localStorage.setItem('qp_last_visit',key); localStorage.setItem('qp_streak',String(streak));
    }
    document.querySelectorAll('[data-streak]').forEach(function(el){
      el.textContent=streak>1?('🔥 '+streak+'-day streak'):'🔥 Day 1 — come back tomorrow to start a streak';
    });
    document.querySelectorAll('[data-best]').forEach(function(el){
      var v=localStorage.getItem(el.getAttribute('data-best'));
      if(v) el.textContent='Best: '+v+(el.getAttribute('data-unit')||'');
    });
  }catch(e){}
  // daily challenge: same pick for everyone on a given date
  var daily=document.getElementById('dailyChallenge');
  if(daily){
    var games=[['Reaction Time Test','/reaction-time-test/','⚡'],['Aim Trainer','/aim-trainer/','🎯'],
      ['Typing Speed Test','/typing-speed-test/','⌨️'],['Memory Sequence Game','/memory-sequence-game/','🧠']];
    var d=new Date(); var seed=d.getFullYear()*372+(d.getMonth()+1)*31+d.getDate();
    var pick=games[seed%games.length];
    daily.querySelector('.big').textContent=pick[2];
    daily.querySelector('h2').textContent='Today’s challenge: '+pick[0];
    var a=daily.querySelector('a'); a.href=pick[1]; a.textContent='Play today’s challenge';
  }
})();
"""


ASSET_V = hashlib.sha256((CSS + SITE_JS).encode()).hexdigest()[:10]


def esc(s):
    return html.escape(str(s), quote=True)


def card(item):
    best_key = {
        "reaction-time-test": ("qp_reaction_best", " ms"),
        "aim-trainer": ("qp_aim_best", " hits"),
        "typing-speed-test": ("qp_typing_best", " WPM"),
        "memory-sequence-game": ("qp_memory_best", " levels"),
    }.get(item["slug"])
    best = (f'<span class="best" data-best="{best_key[0]}" data-unit="{best_key[1]}"></span>'
            if best_key else "<span></span>")
    return f"""<a class="card" href="/{item['slug']}/">
  <div class="icon c-{item['color']}" aria-hidden="true">{item['icon']}</div>
  <span class="kind">{item['kind']}</span>
  <h3>{esc(item['name'])}</h3><p>{esc(item['short'])}</p>
  <div class="meta"><span>Play free →</span>{best}</div></a>"""


def house_slot(slug):
    """Reserved future ad slot, filled with an honest house promo for now."""
    others = [i for i in ITEMS if i["slug"] != slug]
    pick = others[sum(slug.encode()) % len(others)]
    return f"""<aside class="house" data-future-ad-slot="mid-page" aria-label="QuillPlay pick">
  <div><strong>{pick['icon']} Try next: {esc(pick['name'])}</strong>
  <p>{esc(pick['short'])} Free, no sign-up, right in your browser.</p></div>
  <a href="/{pick['slug']}/">Open it</a></aside>"""


def page(slug, title, desc, body, keywords="", jsonld=None, og_type="website"):
    canonical = f"{SITE}/" if slug == "" else f"{SITE}/{slug}/"
    ld = ""
    if jsonld:
        ld = ('<script type="application/ld+json">'
              + json.dumps(jsonld, ensure_ascii=False) + "</script>")
    kw = f'<meta name="keywords" content="{esc(keywords)}">' if keywords else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{kw}
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#fffaf2">
<meta name="color-scheme" content="light">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/icon-512.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="stylesheet" href="/assets/style.css?v={ASSET_V}">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap nav">
  <a class="logo" href="/"><span class="logo-mark" aria-hidden="true">🪶</span>{BRAND}</a>
  <nav aria-label="Main">
    <a href="/#games">Games</a><a href="/#tools">Tools</a><a href="/about/">About</a>
  </nav>
</div></header>
<main id="main" class="wrap">
{body}
</main>
<footer><div class="wrap cols">
  <div><strong>{BRAND}</strong> — free mini games &amp; useful tools.<br>
  No sign-up. Scores stay on your device. © <span id="year">2026</span></div>
  <nav aria-label="Footer">
    <a href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/sitemap.xml">Sitemap</a>
  </nav>
</div></footer>
<div id="toast" role="status" aria-live="polite"></div>
<script src="/assets/site.js?v={ASSET_V}" defer></script>
</body>
</html>
"""


def item_page(item, stage_html, prose_html, faqs):
    others = [i for i in ITEMS if i["slug"] != item["slug"]][:4]
    related = "\n".join(card(i) for i in others)
    faq_html = "\n".join(
        f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faqs)
    jsonld = [
        {"@context": "https://schema.org", "@type": "WebApplication",
         "name": item["name"], "url": f"{SITE}/{item['slug']}/",
         "applicationCategory": "GameApplication" if item["kind"] == "Game" else "UtilitiesApplication",
         "operatingSystem": "Any (web browser)", "browserRequirements": "Requires JavaScript",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "description": item["desc"]},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": html.unescape(
                             a.replace("<strong>", "").replace("</strong>", ""))}}
                        for q, a in faqs]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
             {"@type": "ListItem", "position": 2, "name": item["name"],
              "item": f"{SITE}/{item['slug']}/"}]},
    ]
    body = f"""
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › {item['kind']}s › {esc(item['name'])}</nav>
<div class="page-head"><h1>{item['icon']} {esc(item['name'])}</h1><p>{esc(item['desc'])}</p></div>
{stage_html}
{house_slot(item['slug'])}
<div class="prose">
{prose_html}
<h2>Frequently asked questions</h2>
{faq_html}
</div>
<section class="related"><h2 class="sec">Keep playing</h2>
<p class="sub">More free {item['kind'].lower()}s and tools — no sign-up, ever.</p>
<div class="grid">{related}</div></section>
"""
    return page(item["slug"], item["title"], item["desc"], body,
                keywords=item["keywords"], jsonld=jsonld)


def homepage():
    games = "\n".join(card(i) for i in ITEMS if i["kind"] == "Game")
    tools = "\n".join(card(i) for i in ITEMS if i["kind"] == "Tool")
    body = f"""
<div class="hero">
  <h1>Free mini games &amp;<br><span class="pop">useful tools.</span></h1>
  <p>{TAGLINE} Beat your best score, finish the job, then challenge a friend.</p>
  <div class="pills"><span class="pill">✓ No sign-up</span><span class="pill">✓ Works on phone &amp; PC</span>
  <span class="pill">✓ Scores stay on your device</span><span class="pill" data-streak>🔥 Daily streak</span></div>
  <div class="daily" id="dailyChallenge"><span class="big" aria-hidden="true">⚡</span>
    <div><h2>Today’s challenge</h2><p>One game, picked fresh every day. Same challenge for everyone.</p></div>
    <a href="/reaction-time-test/">Play today’s challenge</a></div>
</div>
<section id="games"><h2 class="sec">🎮 Mini games</h2>
<p class="sub">Thirty seconds to learn, hard to put down. Every score can be shared as a challenge.</p>
<div class="grid">{games}</div></section>
{house_slot('home')}
<section id="tools"><h2 class="sec">🧰 Useful tools</h2>
<p class="sub">Fast, private, and free. Your files and text never leave your device.</p>
<div class="grid">{tools}</div></section>
<section><h2 class="sec">Why QuillPlay?</h2>
<p class="sub">Built to be the page you bookmark: instant, honest, and actually fun.</p>
<div class="why">
  <div><h3>⚡ Instant</h3><p>No downloads, no accounts, no waiting rooms. Tap a card and you are already playing.</p></div>
  <div><h3>🔒 Private by design</h3><p>Scores, streaks, images, and text stay in your browser. We cannot see them, so we cannot leak them.</p></div>
  <div><h3>🏆 Beat-your-best</h3><p>Every game saves your best score on your device and turns it into a one-tap challenge for friends.</p></div>
  <div><h3>📱 Phone + PC</h3><p>Big tap targets, keyboard support, and layouts that fit small screens without pinching or squinting.</p></div>
</div></section>
"""
    jsonld = {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND,
              "url": SITE + "/", "description": TAGLINE}
    return page("", "QuillPlay — Free Mini Games & Useful Tools, No Sign-Up",
                "Play free mini games and use useful tools in your browser: reaction time test, aim trainer, typing test, memory game, countdown timer, image resizer, and word counter. No sign-up.",
                body, keywords="free mini games, online tools, reaction time test, aim trainer, typing test",
                jsonld=jsonld)


def reaction_page():
    item = BY_SLUG["reaction-time-test"]
    stage = """
<div class="stage">
  <div class="stats">
    <div class="stat"><b id="rLast">—</b><span>Last try</span></div>
    <div class="stat"><b id="rBest">—</b><span>Your best</span></div>
    <div class="stat"><b id="rAvg">—</b><span>Average</span></div>
    <div class="stat"><b id="rTries">0</b><span>Tries</span></div>
  </div>
  <button id="reactPanel" type="button">
    <span class="big" id="rTitle">Tap to start</span>
    <span id="rHint">Wait for green… then tap as fast as you can.</span>
  </button>
  <div class="row">
    <button class="btn alt" id="rShare" data-share="Think you can beat my reaction time?">🏆 Challenge a friend</button>
  </div>
</div>
<script>
(function(){
  var panel=document.getElementById('reactPanel'),title=document.getElementById('rTitle'),
      hint=document.getElementById('rHint'),state='idle',timer=null,goAt=0,tries=[];
  var best=parseInt(localStorage.getItem('qp_reaction_best')||'0',10);
  function show(){
    document.getElementById('rBest').textContent=best?best+' ms':'—';
    document.getElementById('rTries').textContent=tries.length;
    document.getElementById('rAvg').textContent=tries.length?
      Math.round(tries.reduce(function(a,b){return a+b},0)/tries.length)+' ms':'—';
    if(best) document.getElementById('rShare').setAttribute('data-share',
      'My best reaction time is '+best+' ms. Think you can beat it?');
  }
  function arm(){
    state='waiting';panel.className='wait';title.textContent='Wait for green…';
    hint.textContent='Do not tap yet. The green can come at any moment.';
    timer=setTimeout(function(){state='go';panel.className='go';goAt=performance.now();
      title.textContent='TAP!';hint.textContent='';},1200+Math.random()*2600);
  }
  panel.addEventListener('click',function(){
    if(state==='idle'||state==='done'){arm();}
    else if(state==='waiting'){
      clearTimeout(timer);state='done';panel.className='';
      title.textContent='Too soon! 😅';hint.textContent='You tapped before green. Tap to try again.';
    }else if(state==='go'){
      var ms=Math.round(performance.now()-goAt);state='done';panel.className='done';
      tries.push(ms);
      if(!best||ms<best){best=ms;localStorage.setItem('qp_reaction_best',String(best));}
      document.getElementById('rLast').textContent=ms+' ms';
      title.textContent=ms+' ms';
      hint.textContent=(ms<200?'Lightning. Seriously fast.':ms<260?'Fast! Above average.':
        ms<340?'Solid. One more try?':'Warm up those fingers — tap to retry.');
      show();
    }
  });
  show();
})();
</script>"""
    prose = """
<h2>How the reaction time test works</h2>
<p>Tap the panel to start, wait while it is red, and tap the instant it turns green. Your score is the time between the green appearing and your tap, measured in milliseconds (ms). Lower is faster. Tap too early and the try does not count — guessing is not a reflex.</p>
<h2>What is a good reaction time?</h2>
<table><tr><th>Score</th><th>Level</th></tr>
<tr><td>Under 180 ms</td><td>Elite — pro-gamer territory</td></tr>
<tr><td>180–230 ms</td><td>Very fast</td></tr>
<tr><td>230–290 ms</td><td>Above average</td></tr>
<tr><td>290–360 ms</td><td>Average</td></tr>
<tr><td>Over 360 ms</td><td>Keep practicing — or grab some sleep</td></tr></table>
<p>Your device matters a little: a high-refresh-rate screen and a wired mouse can shave off a few milliseconds compared with a slow touchscreen. Compare scores on the same device for the fairest challenge.</p>
<h2>Tips to get faster</h2>
<ul><li>Watch the whole panel, not one corner — peripheral vision spots the color change sooner.</li>
<li>Keep your finger or mouse relaxed and hovering; tension slows the tap.</li>
<li>Take breaks. Reaction time gets worse when you are tired or tilted.</li>
<li>Do five tries and chase your average, not just one lucky score.</li></ul>
"""
    faqs = [
        ("What is the average human reaction time?",
         "For a simple visual signal like this green panel, most people score roughly <strong>250–350 ms</strong>. Trained gamers and athletes often reach 180–230 ms."),
        ("Does my phone or computer affect my score?",
         "Yes, a little. Screen refresh rate, touch latency, and mouse polling all add small delays. That is why the fairest friend challenge uses the same kind of device."),
        ("Is my score saved?",
         "Your best score is saved only in your own browser on this device. Nothing is uploaded, and there is no account."),
    ]
    return item_page(item, stage, prose, faqs)


def aim_page():
    item = BY_SLUG["aim-trainer"]
    stage = """
<div class="stage">
  <div class="stats">
    <div class="stat"><b id="aTime">30.0s</b><span>Time left</span></div>
    <div class="stat"><b id="aHits">0</b><span>Hits</span></div>
    <div class="stat"><b id="aAcc">—</b><span>Accuracy</span></div>
    <div class="stat"><b id="aBest">—</b><span>Your best</span></div>
  </div>
  <div id="arena" role="application" aria-label="Aim trainer arena">
    <button id="target" type="button" aria-label="Target"></button>
  </div>
  <div class="row">
    <button class="btn" id="aStart" type="button">▶ Start 30 seconds</button>
    <button class="btn alt" id="aShare" data-share="Think you can beat my aim trainer score?">🏆 Challenge a friend</button>
  </div>
</div>
<script>
(function(){
  var arena=document.getElementById('arena'),target=document.getElementById('target'),
      startBtn=document.getElementById('aStart'),hits=0,shots=0,playing=false,endAt=0,raf=null;
  var best=parseInt(localStorage.getItem('qp_aim_best')||'0',10);
  function show(){
    document.getElementById('aHits').textContent=hits;
    document.getElementById('aAcc').textContent=shots?Math.round(hits/shots*100)+'%':'—';
    document.getElementById('aBest').textContent=best?best+' hits':'—';
    if(best)document.getElementById('aShare').setAttribute('data-share',
      'I hit '+best+' targets in 30 seconds on the aim trainer. Beat that?');
  }
  function place(){
    var r=arena.getBoundingClientRect(),pad=44;
    target.style.left=(pad+Math.random()*(r.width-pad*2))+'px';
    target.style.top=(pad+Math.random()*(r.height-pad*2))+'px';
  }
  function tick(){
    var left=Math.max(0,(endAt-performance.now())/1000);
    document.getElementById('aTime').textContent=left.toFixed(1)+'s';
    if(left<=0){finish();return;}
    raf=requestAnimationFrame(tick);
  }
  function finish(){
    playing=false;target.style.display='none';cancelAnimationFrame(raf);
    document.getElementById('aTime').textContent='0.0s';
    startBtn.disabled=false;startBtn.textContent='↻ Play again';
    if(hits>best){best=hits;localStorage.setItem('qp_aim_best',String(best));
      if(window.qpToast)qpToast('New best: '+best+' hits! 🎯');}
    show();
  }
  startBtn.addEventListener('click',function(){
    hits=0;shots=0;playing=true;startBtn.disabled=true;
    target.style.display='block';place();show();
    endAt=performance.now()+30000;tick();
  });
  target.addEventListener('pointerdown',function(e){
    e.stopPropagation();if(!playing)return;
    hits++;shots++;place();show();
  });
  arena.addEventListener('pointerdown',function(){
    if(!playing)return;shots++;show();
  });
  show();
})();
</script>"""
    prose = """
<h2>How the aim trainer works</h2>
<p>Press start and a target appears somewhere in the arena. Click or tap it as fast as you can — a new target pops up instantly, and you have 30 seconds to hit as many as possible. Misses count against your accuracy, so wild clicking is not a strategy.</p>
<h2>What is a good score?</h2>
<table><tr><th>Hits in 30s</th><th>Level</th></tr>
<tr><td>40+</td><td>Sharp — FPS-ready</td></tr>
<tr><td>30–39</td><td>Strong</td></tr>
<tr><td>20–29</td><td>Solid</td></tr>
<tr><td>10–19</td><td>Warming up</td></tr>
<tr><td>Under 10</td><td>Everyone starts somewhere</td></tr></table>
<h2>Tips to hit more targets</h2>
<ul><li>Move to the target in one smooth motion, then click — do not chase it in little steps.</li>
<li>Keep your eyes on the target, not your cursor.</li>
<li>Accuracy first: a missed click costs the same time as a hit but scores nothing.</li>
<li>On a mouse, a comfortable sensitivity you can control beats a fast one you cannot.</li></ul>
"""
    faqs = [
        ("Does the aim trainer work on a phone?",
         "Yes. Targets are big tap-friendly circles and the arena fits small screens. Scores on touch and mouse are not directly comparable, so challenge friends on similar devices."),
        ("How is accuracy calculated?",
         "Accuracy is hits divided by total clicks or taps during the 30 seconds, shown as a percentage."),
        ("Is my best score saved?",
         "Yes, in your own browser on this device only. No account and no upload."),
    ]
    return item_page(item, stage, prose, faqs)


def typing_page():
    item = BY_SLUG["typing-speed-test"]
    stage = """
<div class="stage">
  <div class="stats">
    <div class="stat"><b id="tWpm">—</b><span>Words / min</span></div>
    <div class="stat"><b id="tAcc">—</b><span>Accuracy</span></div>
    <div class="stat"><b id="tBest">—</b><span>Your best</span></div>
    <div class="stat"><b id="tProg">0%</b><span>Progress</span></div>
  </div>
  <div id="sentence" aria-label="Sentence to type"></div>
  <textarea id="typeBox" rows="3" placeholder="Start typing here — the timer starts on your first key…"
    autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Type the sentence here"></textarea>
  <div class="row">
    <button class="btn" id="tNew" type="button">↻ New sentence</button>
    <button class="btn alt" id="tShare" data-share="Think you can beat my typing speed?">🏆 Challenge a friend</button>
  </div>
</div>
<script>
(function(){
  var sentences=[
    "The quick brown fox jumps over the lazy dog near the river bank.",
    "Practice makes progress, and small steps every day beat one giant leap.",
    "A curious mind asks better questions and finds brighter answers.",
    "She packed her bag, checked the map twice, and set off before sunrise.",
    "Good tools feel invisible: they help you finish the job and get out of the way.",
    "The library was quiet except for the soft turning of pages and rain outside."
  ];
  var box=document.getElementById('typeBox'),view=document.getElementById('sentence'),
      sentence='',startAt=0,done=false,idx=Math.floor(Math.random()*sentences.length);
  var best=parseInt(localStorage.getItem('qp_typing_best')||'0',10);
  function showBest(){
    document.getElementById('tBest').textContent=best?best+' WPM':'—';
    if(best)document.getElementById('tShare').setAttribute('data-share',
      'I type at '+best+' words per minute. Think you can beat me?');
  }
  function load(){
    sentence=sentences[idx%sentences.length];idx++;
    box.value='';startAt=0;done=false;
    document.getElementById('tWpm').textContent='—';
    document.getElementById('tAcc').textContent='—';
    document.getElementById('tProg').textContent='0%';
    render('');box.focus();
  }
  function render(typed){
    var out='';
    for(var i=0;i<sentence.length;i++){
      var ch=sentence[i]===' '?'&nbsp;':sentence[i];
      if(i<typed.length) out+='<span class="'+(typed[i]===sentence[i]?'ok':'bad')+'">'+ch+'</span>';
      else out+=ch;
    }
    view.innerHTML=out;
  }
  box.addEventListener('input',function(){
    if(done)return;
    var typed=box.value;
    if(!startAt&&typed.length)startAt=performance.now();
    render(typed);
    var correct=0;
    for(var i=0;i<typed.length&&i<sentence.length;i++)if(typed[i]===sentence[i])correct++;
    var mins=startAt?(performance.now()-startAt)/60000:0;
    var wpm=mins>0?Math.round((correct/5)/mins):0;
    document.getElementById('tWpm').textContent=typed.length?wpm:'—';
    document.getElementById('tAcc').textContent=typed.length?Math.round(correct/typed.length*100)+'%':'—';
    document.getElementById('tProg').textContent=Math.min(100,Math.round(typed.length/sentence.length*100))+'%';
    if(typed.length>=sentence.length){
      done=true;
      if(wpm>best){best=wpm;localStorage.setItem('qp_typing_best',String(best));
        if(window.qpToast)qpToast('New best: '+best+' WPM! ⌨️');}
      showBest();
    }
  });
  document.getElementById('tNew').addEventListener('click',load);
  showBest();load();
})();
</script>"""
    prose = """
<h2>How the typing speed test works</h2>
<p>Type the sentence exactly as shown. The timer starts on your first keystroke and stops when you finish the sentence. Your speed is measured in <strong>words per minute (WPM)</strong>, where one “word” counts as five correct characters — the standard typing-test definition. Accuracy shows how many of your typed characters were correct.</p>
<h2>What is a good typing speed?</h2>
<table><tr><th>Speed</th><th>Level</th></tr>
<tr><td>80+ WPM</td><td>Very fast — professional level</td></tr>
<tr><td>60–79 WPM</td><td>Fast</td></tr>
<tr><td>40–59 WPM</td><td>Above average</td></tr>
<tr><td>25–39 WPM</td><td>Average</td></tr>
<tr><td>Under 25 WPM</td><td>Beginner — it climbs quickly with practice</td></tr></table>
<h2>Tips to type faster</h2>
<ul><li>Accuracy first. Fixing mistakes costs more time than typing slightly slower.</li>
<li>Look at the sentence, not your hands — your fingers learn the map faster that way.</li>
<li>Keep wrists relaxed and use all ten fingers if you can.</li>
<li>Short daily practice beats one long session once a month.</li></ul>
"""
    faqs = [
        ("How is WPM calculated?",
         "Words per minute equals correct characters divided by five, divided by the minutes you took. Five characters count as one standard word."),
        ("Can I take the typing test on my phone?",
         "Yes, but phone keyboards with autocorrect turned off are much slower than a real keyboard. Compare scores on similar devices for a fair challenge."),
        ("Is anything I type uploaded?",
         "No. The test runs entirely in your browser and only your best WPM is saved on your device."),
    ]
    return item_page(item, stage, prose, faqs)


def memory_page():
    item = BY_SLUG["memory-sequence-game"]
    stage = """
<div class="stage">
  <div class="stats">
    <div class="stat"><b id="mLevel">—</b><span>Level</span></div>
    <div class="stat"><b id="mBest">—</b><span>Your best</span></div>
    <div class="stat"><b id="mState">Ready</b><span>Status</span></div>
  </div>
  <p id="memMsg">Press start and watch the pattern.</p>
  <div class="pads" role="group" aria-label="Memory pads">
    <button class="pad" data-pad="0" type="button" aria-label="Red pad"></button>
    <button class="pad" data-pad="1" type="button" aria-label="Teal pad"></button>
    <button class="pad" data-pad="2" type="button" aria-label="Amber pad"></button>
    <button class="pad" data-pad="3" type="button" aria-label="Purple pad"></button>
  </div>
  <div class="row" style="justify-content:center">
    <button class="btn" id="mStart" type="button">▶ Start game</button>
    <button class="btn alt" id="mShare" data-share="Think you can beat my memory sequence level?">🏆 Challenge a friend</button>
  </div>
</div>
<script>
(function(){
  var pads=[].slice.call(document.querySelectorAll('.pad')),
      msg=document.getElementById('memMsg'),seq=[],input=0,accepting=false;
  var best=parseInt(localStorage.getItem('qp_memory_best')||'0',10);
  function show(){
    document.getElementById('mLevel').textContent=seq.length||'—';
    document.getElementById('mBest').textContent=best?best+' levels':'—';
    if(best)document.getElementById('mShare').setAttribute('data-share',
      'I reached level '+best+' in the memory sequence game. Beat that?');
  }
  function flash(i,ms){
    return new Promise(function(res){
      pads[i].classList.add('lit');
      setTimeout(function(){pads[i].classList.remove('lit');setTimeout(res,140);},ms);
    });
  }
  function playSeq(){
    accepting=false;
    document.getElementById('mState').textContent='Watch';
    msg.textContent='Watch the pattern…';
    var chain=Promise.resolve();
    seq.forEach(function(p){chain=chain.then(function(){return flash(p,420);});});
    chain.then(function(){
      accepting=true;input=0;
      document.getElementById('mState').textContent='Your turn';
      msg.textContent='Your turn — repeat '+seq.length+' step'+(seq.length>1?'s':'')+'.';
    });
  }
  function next(){
    seq.push(Math.floor(Math.random()*4));show();playSeq();
  }
  function gameOver(){
    accepting=false;
    var reached=seq.length-1;
    if(reached>best){best=reached;localStorage.setItem('qp_memory_best',String(best));}
    document.getElementById('mState').textContent='Game over';
    msg.textContent='Game over! You cleared '+reached+' level'+(reached===1?'':'s')+'. Press start to retry.';
    seq=[];show();
  }
  pads.forEach(function(pad,i){
    pad.addEventListener('click',function(){
      if(!accepting)return;
      flash(i,220);
      if(i!==seq[input]){gameOver();return;}
      input++;
      if(input===seq.length){
        accepting=false;
        msg.textContent='Level '+seq.length+' cleared! 🎉';
        document.getElementById('mState').textContent='Nice!';
        setTimeout(next,800);
      }
    });
  });
  document.getElementById('mStart').addEventListener('click',function(){
    seq=[];next();
  });
  show();
})();
</script>"""
    prose = """
<h2>How the memory sequence game works</h2>
<p>The game flashes a pattern of colored pads. When it finishes, repeat the pattern from memory by tapping the pads in the same order. Every level adds one more step. One wrong tap ends the run — how many levels can you clear?</p>
<h2>What is a good score?</h2>
<table><tr><th>Levels cleared</th><th>Level</th></tr>
<tr><td>15+</td><td>Memory master</td></tr>
<tr><td>10–14</td><td>Excellent</td></tr>
<tr><td>7–9</td><td>Strong</td></tr>
<tr><td>4–6</td><td>Solid</td></tr>
<tr><td>1–3</td><td>Warming up</td></tr></table>
<h2>Tips to remember longer patterns</h2>
<ul><li>Say the colors quietly in your head as they flash — hearing the list helps store it.</li>
<li>Group steps into chunks of three or four instead of one long chain.</li>
<li>Picture the path your finger will travel, not just the colors.</li>
<li>Stay calm after a near-miss; rushing the next tap is how runs end.</li></ul>
"""
    faqs = [
        ("Is this like the classic Simon game?",
         "It is inspired by the same idea: watch a growing sequence of colors and repeat it from memory. This version is free in your browser with no download."),
        ("Does the pattern get faster?",
         "The pattern gets one step longer every level. The flash speed stays friendly so the challenge is memory, not reflexes."),
        ("Is my best level saved?",
         "Yes, in your own browser on this device only."),
    ]
    return item_page(item, stage, prose, faqs)


def timer_page():
    item = BY_SLUG["fullscreen-countdown-timer"]
    stage = """
<div class="stage">
  <div id="timerStage">
    <div id="clock" aria-live="off">05:00</div>
    <div id="timerBar"><div id="timerFill"></div></div>
    <p id="timerMsg" style="margin:10px 0 0;color:#cfd6ff">Pick a time and press start.</p>
  </div>
  <div class="row">
    <label class="field">Minutes<input id="tMin" type="number" min="0" max="999" value="5"></label>
    <label class="field">Seconds<input id="tSec" type="number" min="0" max="59" value="0"></label>
    <button class="btn" id="tStart" type="button">▶ Start</button>
    <button class="btn alt" id="tPause" type="button" disabled>⏸ Pause</button>
    <button class="btn alt" id="tReset" type="button">↻ Reset</button>
    <button class="btn alt" id="tFull" type="button">⛶ Fullscreen</button>
  </div>
  <div class="row" aria-label="Quick presets">
    <button class="btn alt preset" data-secs="30" type="button">30s</button>
    <button class="btn alt preset" data-secs="60" type="button">1 min</button>
    <button class="btn alt preset" data-secs="300" type="button">5 min</button>
    <button class="btn alt preset" data-secs="600" type="button">10 min</button>
    <button class="btn alt preset" data-secs="1500" type="button">25 min focus</button>
  </div>
</div>
<script>
(function(){
  var clock=document.getElementById('clock'),fill=document.getElementById('timerFill'),
      msg=document.getElementById('timerMsg'),total=300,left=300,endAt=0,raf=null,running=false;
  function fmt(s){
    s=Math.max(0,Math.ceil(s));
    var h=Math.floor(s/3600),m=Math.floor(s%3600/60),sec=s%60;
    function p(n){return (n<10?'0':'')+n;}
    return h?h+':'+p(m)+':'+p(sec):p(m)+':'+p(sec);
  }
  function draw(){
    clock.textContent=fmt(left);
    fill.style.width=(total?left/total*100:0)+'%';
    document.title=running?fmt(left)+' — Countdown Timer | QuillPlay':
      'Fullscreen Countdown Timer — Free Online Timer With Sound | QuillPlay';
  }
  function beep(){
    try{
      var ctx=new (window.AudioContext||window.webkitAudioContext)();
      [0,0.35,0.7].forEach(function(off){
        var o=ctx.createOscillator(),g=ctx.createGain();
        o.frequency.value=880;o.connect(g);g.connect(ctx.destination);
        g.gain.setValueAtTime(0.25,ctx.currentTime+off);
        g.gain.exponentialRampToValueAtTime(0.001,ctx.currentTime+off+0.3);
        o.start(ctx.currentTime+off);o.stop(ctx.currentTime+off+0.32);
      });
    }catch(e){}
    if(navigator.vibrate)navigator.vibrate([200,100,200]);
  }
  function tick(){
    left=Math.max(0,(endAt-performance.now())/1000);draw();
    if(left<=0){
      running=false;msg.textContent='⏰ Time is up!';
      document.getElementById('tPause').disabled=true;
      document.getElementById('tStart').textContent='▶ Start again';
      beep();draw();return;
    }
    raf=requestAnimationFrame(tick);
  }
  function setFromInputs(){
    var m=parseInt(document.getElementById('tMin').value||'0',10),
        s=parseInt(document.getElementById('tSec').value||'0',10);
    total=Math.max(1,m*60+s);left=total;draw();
  }
  document.getElementById('tStart').addEventListener('click',function(){
    if(!running&&left<=0)setFromInputs();
    if(!running&&left===total)setFromInputs();
    running=true;endAt=performance.now()+left*1000;
    msg.textContent='Counting down…';
    document.getElementById('tPause').disabled=false;
    this.textContent='▶ Running…';
    cancelAnimationFrame(raf);tick();
  });
  document.getElementById('tPause').addEventListener('click',function(){
    if(!running)return;
    running=false;cancelAnimationFrame(raf);
    left=Math.max(0,(endAt-performance.now())/1000);
    msg.textContent='Paused at '+fmt(left)+'.';
    document.getElementById('tStart').textContent='▶ Resume';
    this.disabled=true;draw();
  });
  document.getElementById('tReset').addEventListener('click',function(){
    running=false;cancelAnimationFrame(raf);setFromInputs();
    msg.textContent='Pick a time and press start.';
    document.getElementById('tStart').textContent='▶ Start';
    document.getElementById('tPause').disabled=true;draw();
  });
  document.getElementById('tFull').addEventListener('click',function(){
    var el=document.getElementById('timerStage');
    if(document.fullscreenElement)document.exitFullscreen();
    else if(el.requestFullscreen)el.requestFullscreen();
  });
  document.querySelectorAll('.preset').forEach(function(b){
    b.addEventListener('click',function(){
      var secs=parseInt(b.getAttribute('data-secs'),10);
      document.getElementById('tMin').value=Math.floor(secs/60);
      document.getElementById('tSec').value=secs%60;
      running=false;cancelAnimationFrame(raf);setFromInputs();
      msg.textContent='Ready: '+fmt(total)+'. Press start.';
      document.getElementById('tStart').textContent='▶ Start';
    });
  });
  ['tMin','tSec'].forEach(function(id){
    document.getElementById(id).addEventListener('change',function(){
      if(!running)setFromInputs();
    });
  });
  draw();
})();
</script>"""
    prose = """
<h2>How to use the fullscreen countdown timer</h2>
<p>Type your minutes and seconds, or tap a preset like 30 seconds, 5 minutes, or the 25-minute focus timer. Press start, then hit <strong>Fullscreen</strong> for a giant clock that is easy to read across a classroom, kitchen, or gym. Pause and resume any time; when the countdown reaches zero you will hear three beeps and feel a vibration on supported phones.</p>
<h2>Good uses for a big countdown</h2>
<ul><li><strong>Study and homework:</strong> 25 minutes of focus, then a 5-minute break.</li>
<li><strong>Classrooms:</strong> timed quizzes, clean-up races, and “beat the clock” challenges.</li>
<li><strong>Cooking:</strong> a timer you can read with flour on your hands.</li>
<li><strong>Games and workouts:</strong> rounds, rests, and plank challenges.</li></ul>
<p>The tab title also shows the remaining time, so you can glance at it while working in another tab. Keep the tab open — closing it stops the timer, like closing a kitchen timer’s lid on the beep.</p>
"""
    faqs = [
        ("Does the timer make a sound when it finishes?",
         "Yes — three beeps, plus vibration on phones that support it. Make sure your device volume is on and the tab is not muted."),
        ("Can I use it as a classroom timer?",
         "That is exactly what fullscreen mode is for. The numbers are huge, there are no pop-ups, and presets cover common class activities."),
        ("Does the timer keep running in another tab?",
         "Yes, and the tab title shows the remaining time. Browsers may slow background tabs, so for split-second accuracy keep the timer visible."),
    ]
    return item_page(item, stage, prose, faqs)


def image_page():
    item = BY_SLUG["image-resizer-no-upload"]
    stage = """
<div class="stage">
  <div class="drop" id="drop" role="button" tabindex="0" aria-label="Choose an image to resize">
    <div style="font-size:2.6rem" aria-hidden="true">🖼️</div>
    <strong>Tap to choose an image</strong> or drag &amp; drop it here.<br>
    <span style="color:var(--muted)">It never leaves your device — resizing happens in your browser.</span>
    <input id="file" type="file" accept="image/*" hidden>
  </div>
  <img id="preview" alt="Preview of your image">
  <p id="imgInfo" style="text-align:center;color:var(--muted);font-weight:700"></p>
  <div class="row">
    <label class="field">Width (px)<input id="w" type="number" min="1" max="20000"></label>
    <label class="field">Height (px)<input id="h" type="number" min="1" max="20000"></label>
    <label class="field">Format
      <select id="fmt"><option value="image/png">PNG</option>
      <option value="image/jpeg">JPEG</option><option value="image/webp">WebP</option></select></label>
    <label class="field">Quality <span id="qVal">90%</span>
      <input id="q" type="range" min="10" max="100" value="90"></label>
  </div>
  <div class="row">
    <button class="btn alt preset-w" data-w="1920" type="button">1920 wide</button>
    <button class="btn alt preset-w" data-w="1280" type="button">1280 wide</button>
    <button class="btn alt preset-w" data-w="800" type="button">800 wide</button>
    <button class="btn alt preset-w" data-w="400" type="button">400 wide</button>
    <a class="btn" id="download" href="#" download="quillplay-resized.png" style="display:none">⬇ Download resized image</a>
  </div>
  <p id="outInfo" style="color:var(--muted);font-weight:700"></p>
</div>
<script>
(function(){
  var drop=document.getElementById('drop'),file=document.getElementById('file'),
      preview=document.getElementById('preview'),img=new Image(),loaded=false,ratio=1,
      origName='image';
  function kb(n){return n>1048576?(n/1048576).toFixed(2)+' MB':Math.max(1,Math.round(n/1024))+' KB';}
  function render(){
    if(!loaded)return;
    var w=Math.max(1,parseInt(document.getElementById('w').value||'1',10)),
        h=Math.max(1,parseInt(document.getElementById('h').value||'1',10)),
        fmt=document.getElementById('fmt').value,
        q=parseInt(document.getElementById('q').value,10)/100;
    var canvas=document.createElement('canvas');canvas.width=w;canvas.height=h;
    var ctx=canvas.getContext('2d');
    if(fmt==='image/jpeg'){ctx.fillStyle='#ffffff';ctx.fillRect(0,0,w,h);}
    ctx.drawImage(img,0,0,w,h);
    canvas.toBlob(function(blob){
      if(!blob){document.getElementById('outInfo').textContent=
        'That format is not supported by this browser — try PNG.';return;}
      var a=document.getElementById('download');
      if(a.dataset.url)URL.revokeObjectURL(a.dataset.url);
      var url=URL.createObjectURL(blob);a.dataset.url=url;a.href=url;
      var ext=fmt==='image/png'?'png':fmt==='image/jpeg'?'jpg':'webp';
      a.download=origName+'-'+w+'x'+h+'.'+ext;
      a.style.display='inline-block';
      document.getElementById('outInfo').textContent=
        'Resized: '+w+' × '+h+' px · about '+kb(blob.size)+' · ready to download.';
    },fmt,q);
  }
  function load(f){
    if(!f)return;
    origName=(f.name||'image').replace(/\\.[^.]+$/,'')||'image';
    var url=URL.createObjectURL(f);
    img.onload=function(){
      loaded=true;ratio=img.naturalWidth/img.naturalHeight;
      preview.src=url;preview.style.display='block';
      document.getElementById('w').value=img.naturalWidth;
      document.getElementById('h').value=img.naturalHeight;
      document.getElementById('imgInfo').textContent=
        'Original: '+img.naturalWidth+' × '+img.naturalHeight+' px · '+kb(f.size)+
        ' · processed locally, never uploaded.';
      render();
    };
    img.onerror=function(){
      document.getElementById('imgInfo').textContent=
        'That file could not be read as an image in this browser. Try a JPG, PNG, or WebP.';
    };
    img.src=url;
  }
  drop.addEventListener('click',function(){file.click();});
  drop.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();file.click();}});
  file.addEventListener('change',function(){load(file.files[0]);});
  ['dragenter','dragover'].forEach(function(ev){drop.addEventListener(ev,function(e){
    e.preventDefault();drop.classList.add('over');});});
  ['dragleave','drop'].forEach(function(ev){drop.addEventListener(ev,function(e){
    e.preventDefault();drop.classList.remove('over');});});
  drop.addEventListener('drop',function(e){load(e.dataTransfer.files[0]);});
  document.getElementById('w').addEventListener('input',function(){
    if(!loaded)return;
    var w=parseInt(this.value||'0',10);
    if(w>0)document.getElementById('h').value=Math.max(1,Math.round(w/ratio));
    render();
  });
  document.getElementById('h').addEventListener('input',function(){
    if(!loaded)return;
    var h=parseInt(this.value||'0',10);
    if(h>0)document.getElementById('w').value=Math.max(1,Math.round(h*ratio));
    render();
  });
  ['fmt','q'].forEach(function(id){
    document.getElementById(id).addEventListener('input',function(){
      document.getElementById('qVal').textContent=document.getElementById('q').value+'%';
      render();
    });
  });
  document.querySelectorAll('.preset-w').forEach(function(b){
    b.addEventListener('click',function(){
      if(!loaded){if(window.qpToast)qpToast('Choose an image first 🖼️');return;}
      var w=parseInt(b.getAttribute('data-w'),10);
      document.getElementById('w').value=w;
      document.getElementById('h').value=Math.max(1,Math.round(w/ratio));
      render();
    });
  });
})();
</script>"""
    prose = """
<h2>How to resize an image with no upload</h2>
<p>Choose or drag in a photo, set the new width (the height follows automatically to keep the shape correct), pick PNG, JPEG, or WebP, and download. The whole job happens inside your browser using your device’s own processor — <strong>your image is never uploaded to a server</strong>, which makes this safe for private photos, screenshots, and school or work pictures.</p>
<h2>Which format should you pick?</h2>
<table><tr><th>Format</th><th>Best for</th></tr>
<tr><td>JPEG</td><td>Photos — smallest files, no transparency</td></tr>
<tr><td>PNG</td><td>Logos, screenshots, transparency — larger files</td></tr>
<tr><td>WebP</td><td>Websites — small files with good quality</td></tr></table>
<p>Common sizes: 1920 px wide for full-screen slides, 1280 px for documents and blogs, 800 px for email, and 400 px for thumbnails. Shrinking a huge phone photo to 1280 px wide usually cuts the file size by more than 90%.</p>
"""
    faqs = [
        ("Is my image really not uploaded?",
         "Correct. The resizing code runs in your browser tab. You can even disconnect from the internet after the page loads and it still works."),
        ("Will resizing make my image blurry?",
         "Shrinking keeps images sharp. Enlarging beyond the original size will look soft, because the browser cannot invent detail that was never there."),
        ("Which image types work?",
         "JPG, PNG, WebP, GIF, and most formats your browser can display. Some phone formats like HEIC may need converting first, depending on the browser."),
    ]
    return item_page(item, stage, prose, faqs)


def stretcher_page():
    item = BY_SLUG["face-stretcher"]
    stage = r"""
<div class="stage">
  <div class="sample-row" role="group" aria-label="Choose a starting picture">
    <strong>Start with:</strong>
    <button class="sample-btn" type="button" data-sample="face" aria-pressed="true">😀 Face</button>
    <button class="sample-btn" type="button" data-sample="cat" aria-pressed="false">🐱 Cat</button>
    <button class="sample-btn" type="button" data-sample="rocket" aria-pressed="false">🚀 Rocket</button>
    <button class="sample-btn" type="button" id="warpUpload">📷 Your photo</button>
    <input id="warpFile" type="file" accept="image/*" hidden>
  </div>
  <div class="warp-wrap" id="warpWrap">
    <canvas id="warpCanvas" width="720" height="720" role="img"
      aria-label="Picture you can warp by dragging on it"></canvas>
    <div id="brushRing" aria-hidden="true"></div>
  </div>
  <div class="warp-modes" id="warpModes" role="group" aria-label="Warp mode">
    <button class="warp-mode" type="button" data-mode="stretch" aria-pressed="true"><span class="mi" aria-hidden="true">↔️</span>Stretch</button>
    <button class="warp-mode" type="button" data-mode="bloat" aria-pressed="false"><span class="mi" aria-hidden="true">🎈</span>Bloat</button>
    <button class="warp-mode" type="button" data-mode="pinch" aria-pressed="false"><span class="mi" aria-hidden="true">🤏</span>Pinch</button>
    <button class="warp-mode" type="button" data-mode="swirl" aria-pressed="false"><span class="mi" aria-hidden="true">🌀</span>Swirl</button>
  </div>
  <div class="warp-controls">
    <label class="field">Brush size <span id="brushVal">190</span>
      <input id="warpBrush" type="range" min="60" max="700" value="190"></label>
    <label class="field">Strength <span id="strengthVal">45%</span>
      <input id="warpStrength" type="range" min="5" max="100" value="45"></label>
  </div>
  <p id="warpStatus" aria-live="polite"></p>
  <div class="row" style="justify-content:center">
    <button class="btn alt" id="warpUndo" type="button">↩ Undo</button>
    <button class="btn alt" id="warpReset" type="button">↺ Reset</button>
    <button class="btn alt" id="warpRandom" type="button">🎲 Random curse</button>
    <button class="btn" id="warpDownload" type="button">⬇ Download PNG</button>
    <button class="btn alt" id="warpShare" type="button">↗ Share</button>
  </div>
  <p style="text-align:center;color:var(--muted);font-weight:700;margin:14px 0 0">
    🔒 Your photo never leaves your device — all warping happens in your browser.</p>
</div>
<script>
(function(){
  var canvas=document.getElementById('warpCanvas'),
      ctx=canvas.getContext('2d',{willReadFrequently:true}),
      wrap=document.getElementById('warpWrap'),
      ring=document.getElementById('brushRing'),
      status=document.getElementById('warpStatus'),
      brush=document.getElementById('warpBrush'),
      strength=document.getElementById('warpStrength'),
      undoBtn=document.getElementById('warpUndo'),
      original=document.createElement('canvas'),
      mode='stretch',activePointer=null,last=null,holdTimer=null,undoStack=[];
  var hints={
    stretch:'↔️ Drag on the picture to pull it. Try dragging the mouth corners up for a forced smile!',
    bloat:'🎈 Press and hold on the lips to bloat them bigger and bigger. Release to stop!',
    pinch:'🤏 Lapse Blue: press and hold to collapse everything under your finger into one point. Max brush = full singularity.',
    swirl:'🌀 Press and hold to swirl it around like soft-serve ice cream.'
  };
  function setStatus(t){status.textContent=t;}
  function ellipse(c,x,y,rx,ry,fill){c.beginPath();c.ellipse(x,y,rx,ry,0,0,Math.PI*2);
    if(fill){c.fillStyle=fill;c.fill();}}
  function line(c,x1,y1,x2,y2,color,width){c.beginPath();c.moveTo(x1,y1);c.lineTo(x2,y2);
    c.strokeStyle=color;c.lineWidth=width;c.lineCap='round';c.stroke();}
  function drawFace(c,w,h){
    var g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#dff3ff');g.addColorStop(1,'#fff3d9');
    c.fillStyle=g;c.fillRect(0,0,w,h);
    ellipse(c,90,110,55,55,'rgba(255,209,102,.55)');ellipse(c,650,90,38,38,'rgba(13,181,166,.35)');
    ellipse(c,640,620,70,70,'rgba(239,93,168,.25)');
    ellipse(c,360,790,300,190,'#17203a');
    c.fillStyle='#e8b183';c.fillRect(315,540,90,110);
    ellipse(c,172,370,34,52,'#f4c69a');ellipse(c,548,370,34,52,'#f4c69a');
    ellipse(c,360,320,208,248,'#3b2a20');
    ellipse(c,360,360,186,222,'#f4c69a');
    ellipse(c,360,172,188,78,'#3b2a20');ellipse(c,360,222,172,66,'#f4c69a');
    line(c,238,300,318,288,'#3b2a20',15);line(c,402,288,482,300,'#3b2a20',15);
    ellipse(c,278,345,34,40,'#ffffff');ellipse(c,442,345,34,40,'#ffffff');
    ellipse(c,278,350,16,22,'#17203a');ellipse(c,442,350,16,22,'#17203a');
    ellipse(c,284,342,6,8,'#ffffff');ellipse(c,448,342,6,8,'#ffffff');
    line(c,360,370,342,438,'#d99a68',10);line(c,342,438,374,438,'#d99a68',10);
    ellipse(c,232,452,42,24,'rgba(255,120,150,.45)');ellipse(c,488,452,42,24,'rgba(255,120,150,.45)');
    ellipse(c,360,508,108,60,'#d94f70');ellipse(c,360,508,84,42,'#7f1d2d');
    ellipse(c,360,484,68,22,'#ffffff');ellipse(c,360,532,46,20,'#ff8fa3');
    line(c,238,478,262,502,'#d99a68',8);line(c,482,478,458,502,'#d99a68',8);
  }
  function drawCat(c,w,h){
    var g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#d9f6f1');g.addColorStop(1,'#fff3d9');
    c.fillStyle=g;c.fillRect(0,0,w,h);
    ellipse(c,100,620,70,70,'rgba(245,166,35,.35)');ellipse(c,640,120,48,48,'rgba(124,92,255,.28)');
    ellipse(c,360,800,290,190,'#f59e42');
    c.fillStyle='#f59e42';
    c.beginPath();c.moveTo(190,300);c.lineTo(215,105);c.lineTo(350,215);c.closePath();c.fill();
    c.beginPath();c.moveTo(530,300);c.lineTo(505,105);c.lineTo(370,215);c.closePath();c.fill();
    c.fillStyle='#ffb3c2';
    c.beginPath();c.moveTo(225,265);c.lineTo(238,155);c.lineTo(315,222);c.closePath();c.fill();
    c.beginPath();c.moveTo(495,265);c.lineTo(482,155);c.lineTo(405,222);c.closePath();c.fill();
    ellipse(c,360,385,212,198,'#f7a94b');
    line(c,315,205,315,255,'#d97706',14);line(c,360,195,360,250,'#d97706',14);
    line(c,405,205,405,255,'#d97706',14);
    line(c,175,380,230,392,'#d97706',12);line(c,545,380,490,392,'#d97706',12);
    ellipse(c,360,480,118,82,'#fff7ea');
    ellipse(c,278,365,30,42,'#17203a');ellipse(c,442,365,30,42,'#17203a');
    ellipse(c,288,348,10,14,'#ffffff');ellipse(c,452,348,10,14,'#ffffff');
    c.fillStyle='#ef5da8';c.beginPath();c.moveTo(332,448);c.lineTo(388,448);
    c.lineTo(360,482);c.closePath();c.fill();
    line(c,360,482,360,502,'#9a3412',8);
    c.beginPath();c.arc(330,500,30,0.15*Math.PI,0.95*Math.PI);
    c.strokeStyle='#9a3412';c.lineWidth=8;c.lineCap='round';c.stroke();
    c.beginPath();c.arc(390,500,30,0.05*Math.PI,0.85*Math.PI);c.stroke();
    line(c,120,455,245,470,'#ffffff',7);line(c,125,505,245,495,'#ffffff',7);
    line(c,600,455,475,470,'#ffffff',7);line(c,595,505,475,495,'#ffffff',7);
    ellipse(c,360,640,120,34,'#0db5a6');ellipse(c,360,668,26,26,'#ffd166');
  }
  function drawRocket(c,w,h){
    var g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#131a33');g.addColorStop(1,'#3b2d7a');
    c.fillStyle=g;c.fillRect(0,0,w,h);
    for(var i=0;i<110;i++){var sx=(i*137+53)%720,sy=(i*89+31)%720;
      ellipse(c,sx,sy,i%7===0?4:2,i%7===0?4:2,'rgba(255,255,255,.9)');}
    ellipse(c,105,625,92,92,'#7c5cff');
    c.beginPath();c.ellipse(105,625,150,36,-0.35,0,Math.PI*2);
    c.strokeStyle='#ffd166';c.lineWidth=14;c.stroke();
    ellipse(c,625,110,42,42,'#f8fafc');ellipse(c,610,98,10,10,'#cbd5e1');
    ellipse(c,360,655,58,105,'#ff8a3d');ellipse(c,360,640,34,78,'#ffd166');
    c.fillStyle='#ff6b5e';
    c.beginPath();c.moveTo(285,470);c.lineTo(185,610);c.lineTo(300,590);c.closePath();c.fill();
    c.beginPath();c.moveTo(435,470);c.lineTo(535,610);c.lineTo(420,590);c.closePath();c.fill();
    c.fillStyle='#f8fafc';c.beginPath();c.moveTo(360,70);
    c.quadraticCurveTo(470,220,445,470);c.quadraticCurveTo(440,590,360,590);
    c.quadraticCurveTo(280,590,275,470);c.quadraticCurveTo(250,220,360,70);c.fill();
    c.fillStyle='#ff6b5e';c.beginPath();c.moveTo(360,70);
    c.quadraticCurveTo(425,160,442,255);c.quadraticCurveTo(360,215,278,255);
    c.quadraticCurveTo(295,160,360,70);c.fill();
    ellipse(c,360,360,72,72,'#0db5a6');ellipse(c,360,360,56,56,'#bdefff');
    ellipse(c,338,338,18,18,'rgba(255,255,255,.85)');
    ellipse(c,360,505,20,20,'#ffd166');
    ellipse(c,255,665,48,30,'rgba(255,255,255,.75)');ellipse(c,465,665,52,32,'rgba(255,255,255,.75)');
  }
  function fitWrap(){
    var aspect=canvas.width/canvas.height;
    wrap.style.maxWidth=Math.min(640,Math.max(260,Math.min(620*aspect,window.innerHeight*0.62*aspect)))+'px';
  }
  function rememberOriginal(){
    original.width=canvas.width;original.height=canvas.height;
    original.getContext('2d').drawImage(canvas,0,0);
  }
  function updateUndo(){undoBtn.disabled=undoStack.length===0;}
  function pushUndo(){
    try{undoStack.push(ctx.getImageData(0,0,canvas.width,canvas.height));
      if(undoStack.length>8)undoStack.shift();}catch(e){}
    updateUndo();
  }
  function loadSample(name){
    canvas.width=720;canvas.height=720;
    if(name==='cat')drawCat(ctx,720,720);
    else if(name==='rocket')drawRocket(ctx,720,720);
    else drawFace(ctx,720,720);
    rememberOriginal();undoStack=[];updateUndo();fitWrap();
    document.querySelectorAll('[data-sample]').forEach(function(b){
      b.setAttribute('aria-pressed',b.getAttribute('data-sample')===name?'true':'false');});
    setStatus(hints[mode]);
  }
  function brushRadius(){return parseInt(brush.value,10)/2*canvas.width/720;}
  function strengthVal(){return parseInt(strength.value,10);}
  function applyWarp(cx,cy,dx,dy,useMode,radius,strengthPct){
    var W=canvas.width,H=canvas.height;
    var x0=Math.max(0,Math.floor(cx-radius)),x1=Math.min(W-1,Math.ceil(cx+radius));
    var y0=Math.max(0,Math.floor(cy-radius)),y1=Math.min(H-1,Math.ceil(cy+radius));
    if(x1<x0||y1<y0)return;
    var sd=ctx.getImageData(0,0,W,H).data;
    var out=ctx.createImageData(x1-x0+1,y1-y0+1),od=out.data;
    var s=strengthPct/100,k=0.01+s*0.055,pinchK=0.02+s*0.11,ang=0.01+s*0.07,stretchScale=0.4+s*1.2;
    if(useMode==='pinch')radius=radius*1.35;
    for(var y=y0;y<=y1;y++){
      for(var x=x0;x<=x1;x++){
        var px=x-cx,py=y-cy,dist=Math.sqrt(px*px+py*py),sx=x,sy=y;
        if(dist<radius){
          var t=dist/radius,fall=(1-t*t);fall=fall*fall;
          if(useMode==='stretch'){sx=x-dx*stretchScale*fall;sy=y-dy*stretchScale*fall;}
          else if(useMode==='bloat'){var f=1-k*fall;sx=cx+px*f;sy=cy+py*f;}
          else if(useMode==='pinch'){var f2=1+pinchK*fall;sx=cx+px*f2;sy=cy+py*f2;}
          else if(useMode==='swirl'){var a=ang*fall,cos=Math.cos(a),sin=Math.sin(a);
            sx=cx+px*cos+py*sin;sy=cy-px*sin+py*cos;}
        }
        sx=Math.max(0,Math.min(W-1.001,sx));sy=Math.max(0,Math.min(H-1.001,sy));
        var ix=Math.floor(sx),iy=Math.floor(sy),fx=sx-ix,fy=sy-iy;
        var jx=Math.min(W-1,ix+1),jy=Math.min(H-1,iy+1);
        var i00=(iy*W+ix)*4,i10=(iy*W+jx)*4,i01=(jy*W+ix)*4,i11=(jy*W+jx)*4;
        var oi=((y-y0)*(x1-x0+1)+(x-x0))*4;
        for(var ch=0;ch<4;ch++){
          var top=sd[i00+ch]*(1-fx)+sd[i10+ch]*fx;
          var bot=sd[i01+ch]*(1-fx)+sd[i11+ch]*fx;
          od[oi+ch]=top*(1-fy)+bot*fy;
        }
      }
    }
    ctx.putImageData(out,x0,y0);
  }
  function pointerPos(e){
    var rect=canvas.getBoundingClientRect();
    return {x:(e.clientX-rect.left)*canvas.width/rect.width,
            y:(e.clientY-rect.top)*canvas.height/rect.height,rect:rect};
  }
  function moveRing(e){
    var rect=canvas.getBoundingClientRect();
    var d=parseInt(brush.value,10)*rect.width/720;
    ring.style.width=d+'px';ring.style.height=d+'px';
    ring.style.left=(e.clientX-rect.left)+'px';
    ring.style.top=(e.clientY-rect.top)+'px';
    ring.style.display='block';
  }
  function stopHold(){if(holdTimer){clearInterval(holdTimer);holdTimer=null;}}
  function endPointer(e){
    if(activePointer===null)return;
    if(e&&e.pointerId!==undefined&&e.pointerId!==activePointer)return;
    activePointer=null;last=null;stopHold();
  }
  canvas.addEventListener('pointerdown',function(e){
    if(activePointer!==null)return;
    e.preventDefault();
    try{canvas.setPointerCapture(e.pointerId);}catch(err){}
    activePointer=e.pointerId;pushUndo();last=pointerPos(e);moveRing(e);
    if(mode!=='stretch'){
      applyWarp(last.x,last.y,0,0,mode,brushRadius(),strengthVal());
      stopHold();
      holdTimer=setInterval(function(){
        if(last&&activePointer!==null)
          applyWarp(last.x,last.y,0,0,mode,brushRadius(),strengthVal());
      },70);
    }
  });
  canvas.addEventListener('pointermove',function(e){
    moveRing(e);
    if(activePointer!==e.pointerId)return;
    var p=pointerPos(e);
    if(mode==='stretch'&&last){
      var dx=p.x-last.x,dy=p.y-last.y;
      if(dx||dy)applyWarp(p.x,p.y,dx,dy,mode,brushRadius(),strengthVal());
    }
    last=p;
  });
  canvas.addEventListener('pointerup',endPointer);
  canvas.addEventListener('pointercancel',endPointer);
  canvas.addEventListener('pointerleave',function(){
    if(activePointer===null)ring.style.display='none';});
  window.addEventListener('blur',function(){endPointer(null);});
  canvas.addEventListener('contextmenu',function(e){e.preventDefault();});
  document.querySelectorAll('.warp-mode').forEach(function(b){
    b.addEventListener('click',function(){
      mode=b.getAttribute('data-mode');stopHold();
      document.querySelectorAll('.warp-mode').forEach(function(o){
        o.setAttribute('aria-pressed',o===b?'true':'false');});
      setStatus(hints[mode]);
    });
  });
  document.querySelectorAll('[data-sample]').forEach(function(b){
    b.addEventListener('click',function(){loadSample(b.getAttribute('data-sample'));});
  });
  var fileInput=document.getElementById('warpFile');
  document.getElementById('warpUpload').addEventListener('click',function(){fileInput.click();});
  function loadFile(f){
    if(!f)return;
    if(f.type&&f.type.indexOf('image/')!==0){
      setStatus('That file is not an image — try a JPG, PNG, or WebP.');return;}
    var url=URL.createObjectURL(f),img=new Image();
    img.onload=function(){
      var scale=Math.min(1,720/Math.max(img.naturalWidth,img.naturalHeight));
      canvas.width=Math.max(1,Math.round(img.naturalWidth*scale));
      canvas.height=Math.max(1,Math.round(img.naturalHeight*scale));
      ctx.drawImage(img,0,0,canvas.width,canvas.height);
      URL.revokeObjectURL(url);
      rememberOriginal();undoStack=[];updateUndo();fitWrap();
      document.querySelectorAll('[data-sample]').forEach(function(b){
        b.setAttribute('aria-pressed','false');});
      setStatus('📷 Your photo is in — and it never left your device. '+hints[mode]);
    };
    img.onerror=function(){URL.revokeObjectURL(url);
      setStatus('That image could not be read in this browser. Try a JPG, PNG, or WebP.');};
    img.src=url;
  }
  fileInput.addEventListener('change',function(){loadFile(fileInput.files[0]);fileInput.value='';});
  ['dragenter','dragover'].forEach(function(ev){
    wrap.addEventListener(ev,function(e){e.preventDefault();});});
  wrap.addEventListener('drop',function(e){
    e.preventDefault();loadFile(e.dataTransfer.files[0]);});
  brush.addEventListener('input',function(){
    document.getElementById('brushVal').textContent=brush.value;});
  strength.addEventListener('input',function(){
    document.getElementById('strengthVal').textContent=strength.value+'%';});
  undoBtn.addEventListener('click',function(){
    var prev=undoStack.pop();updateUndo();
    if(prev&&prev.width===canvas.width&&prev.height===canvas.height){
      ctx.putImageData(prev,0,0);setStatus('↩ Undone. The monster retreats… for now.');}
  });
  document.getElementById('warpReset').addEventListener('click',function(){
    pushUndo();ctx.drawImage(original,0,0);
    setStatus('↺ Back to normal. Boring. Warp it again!');});
  document.getElementById('warpRandom').addEventListener('click',function(){
    pushUndo();
    var modes=['stretch','bloat','pinch','swirl'],W=canvas.width,H=canvas.height;
    for(var i=0;i<9;i++){
      var m=modes[Math.floor(Math.random()*modes.length)];
      var cx=W*(0.25+Math.random()*0.5),cy=H*(0.25+Math.random()*0.5);
      var radius=(90+Math.random()*170)*W/720;
      var str=55+Math.random()*45;
      var reps=m==='stretch'?1:4;
      for(var r=0;r<reps;r++)
        applyWarp(cx,cy,(Math.random()*170-85)*W/720,(Math.random()*170-85)*H/720,
                  m,radius,str);
    }
    setStatus('🎲 Random curse applied! Download it before it escapes.');
  });
  function downloadBlob(blob){
    var a=document.createElement('a');
    a.href=URL.createObjectURL(blob);a.download='quillplay-face-stretcher.png';
    document.body.appendChild(a);a.click();a.remove();
    setTimeout(function(){URL.revokeObjectURL(a.href);},4000);
  }
  document.getElementById('warpDownload').addEventListener('click',function(){
    canvas.toBlob(function(blob){
      if(blob){downloadBlob(blob);setStatus('⬇ Saved! Send the monster to a friend.');}
    },'image/png');
  });
  document.getElementById('warpShare').addEventListener('click',function(){
    canvas.toBlob(function(blob){
      if(!blob)return;
      var file=null;
      try{file=new File([blob],'quillplay-face-stretcher.png',{type:'image/png'});}catch(e){}
      if(file&&navigator.canShare&&navigator.canShare({files:[file]})){
        navigator.share({files:[file],title:'QuillPlay Face Stretcher',
          text:'I made this monster on QuillPlay 🤪'}).catch(function(){});
      }else{
        downloadBlob(blob);
        if(window.qpToast)qpToast('Sharing is not available here — PNG downloaded instead ⬇');
      }
    },'image/png');
  });
  window.qpFaceStretcher={applyWarp:applyWarp,loadSample:loadSample,canvas:canvas};
  loadSample('face');
})();
</script>"""
    prose = """
<h2>How to stretch a face (the forced-smile recipe)</h2>
<p>Pick the built-in face, the cat, the rocket, or <strong>your own photo</strong>, then warp it with four tools. <strong>Stretch</strong> pulls whatever you drag — grab the corners of a mouth and drag them up and out for a glorious forced smile. <strong>Bloat</strong> inflates whatever you press and hold, which is how lips become enormous. <strong>Pinch</strong> shrinks a spot down to a tiny point, and <strong>Swirl</strong> twists it around like soft-serve. Bigger brush, bigger disaster; higher strength, faster disaster.</p>
<h2>The four warp tools</h2>
<table><tr><th>Tool</th><th>What it does</th><th>Best on</th></tr>
<tr><td>↔️ Stretch</td><td>Drags pixels where your finger goes</td><td>Mouth corners, noses, foreheads</td></tr>
<tr><td>🎈 Bloat</td><td>Inflates while you hold</td><td>Lips, eyes, cheeks, bellies</td></tr>
<tr><td>🤏 Pinch</td><td>Collapses everything into one point while you hold — Lapse Blue</td><td>Noses, chins, whole heads, entire faces</td></tr>
<tr><td>🌀 Swirl</td><td>Twists while you hold</td><td>Eyes, patterns, anything brave</td></tr></table>
<p>Made a mistake? <strong>Undo</strong> takes back your last stroke, <strong>Reset</strong> restores the original picture, and <strong>Random curse</strong> lets fate do the warping for you. When the monster is ready, download it as a PNG or share it straight to a friend.</p>
<h2>Private by design</h2>
<p>Your photo is <strong>never uploaded</strong>. The warping code runs entirely in your browser tab on your own device — you can load this page, turn on airplane mode, and keep stretching. Nothing is saved on a server, because there is no server involved at all.</p>
"""
    faqs = [
        ("Is my photo uploaded anywhere?",
         "No. The Face Stretcher runs completely in your browser. Your photo stays on your device the whole time, and closing the tab erases it."),
        ("How do I make the giant-lips look?",
         "Choose Bloat, make the brush about as wide as the mouth, then press and hold right on the lips. Hold longer for bigger lips, and use Undo if you go too far. You will go too far."),
        ("Can I stretch a photo of a famous person?",
         "You can load any photo from your own device and warp it for fun. Just keep it playful — do not use warped pictures to pretend someone really said or did something."),
        ("Why does my photo download at a smaller size?",
         "Photos are capped at 720 pixels on the longest side so warping stays fast and smooth on phones. That is plenty for sharing, stickers, and profile-picture crimes."),
    ]
    return item_page(item, stage, prose, faqs)


def word_page():
    item = BY_SLUG["word-counter"]
    stage = """
<div class="stage">
  <div class="stats">
    <div class="stat"><b id="wWords">0</b><span>Words</span></div>
    <div class="stat"><b id="wChars">0</b><span>Characters</span></div>
    <div class="stat"><b id="wSent">0</b><span>Sentences</span></div>
    <div class="stat"><b id="wRead">0s</b><span>Reading time</span></div>
  </div>
  <textarea id="wordBox" placeholder="Type or paste your text here…"
    aria-label="Text to count"></textarea>
  <div class="row">
    <button class="btn alt" id="wCopy" type="button">📋 Copy text</button>
    <button class="btn alt" id="wClear" type="button">🗑 Clear</button>
    <span style="color:var(--muted);font-weight:700">Nothing is uploaded or saved.</span>
  </div>
</div>
<script>
(function(){
  var box=document.getElementById('wordBox');
  function count(){
    var text=box.value;
    var words=(text.trim().match(/\\S+/g)||[]).length;
    var sentences=(text.match(/[^.!?]+[.!?]+/g)||[]).length;
    var secs=Math.round(words/200*60);
    document.getElementById('wWords').textContent=words;
    document.getElementById('wChars').textContent=text.length;
    document.getElementById('wSent').textContent=sentences;
    document.getElementById('wRead').textContent=
      secs<60?secs+'s':Math.floor(secs/60)+'m '+(secs%60)+'s';
  }
  box.addEventListener('input',count);
  document.getElementById('wClear').addEventListener('click',function(){
    box.value='';count();box.focus();
  });
  document.getElementById('wCopy').addEventListener('click',function(){
    if(navigator.clipboard)navigator.clipboard.writeText(box.value).then(function(){
      if(window.qpToast)qpToast('Text copied 📋');});
  });
  count();
})();
</script>"""
    prose = """
<h2>How the word counter works</h2>
<p>Type or paste any text and the counts update instantly: <strong>words</strong>, <strong>characters</strong> (including spaces), <strong>sentences</strong>, and estimated <strong>reading time</strong> at about 200 words per minute. Everything runs in your browser — your essay, story, or secret diary entry is never uploaded.</p>
<h2>Handy word-count targets</h2>
<table><tr><th>Thing</th><th>Typical length</th></tr>
<tr><td>Short paragraph</td><td>50–100 words</td></tr>
<tr><td>One page, double-spaced</td><td>About 250 words</td></tr>
<tr><td>One page, single-spaced</td><td>About 500 words</td></tr>
<tr><td>Five-minute speech</td><td>About 650–750 words</td></tr>
<tr><td>Short story</td><td>1,000–7,500 words</td></tr></table>
"""
    faqs = [
        ("How are words counted?",
         "Any run of characters separated by spaces counts as one word, which matches how most word processors count."),
        ("Is my text saved anywhere?",
         "No. The counter runs in your browser tab and forgets everything when you close it."),
        ("How is reading time estimated?",
         "At roughly 200 words per minute, a comfortable average reading speed for most adults."),
    ]
    return item_page(item, stage, prose, faqs)


def about_page():
    cards = "\n".join(card(i) for i in ITEMS)
    body = f"""
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › About</nav>
<div class="page-head"><h1>🪶 About QuillPlay</h1>
<p>A tiny independent platform of free mini games and useful tools — built to be instant, private, and fun.</p></div>
<div class="prose">
<h2>What is QuillPlay?</h2>
<p>QuillPlay is a collection of browser games and tools that need no download and no account: a reaction time test, aim trainer, typing speed test, memory sequence game, face stretcher, fullscreen countdown timer, private image resizer, and word counter. Open a page and it just works, on a phone, tablet, Chromebook, or PC.</p>
<h2>Our rules</h2>
<ul>
<li><strong>Instant:</strong> no sign-up walls, no fake download buttons, no waiting rooms.</li>
<li><strong>Private:</strong> scores and streaks live in your browser; images and text are processed on your device.</li>
<li><strong>Honest:</strong> if advertising ever appears here, it will be clearly labeled, viewable, and never hidden or disguised as a game button.</li>
<li><strong>Always improving:</strong> new games and tools are added over time, guided by what players actually replay.</li>
</ul>
<h2>How does QuillPlay stay free?</h2>
<p>Right now it costs almost nothing to run because everything is a fast static page. In the future, clearly labeled advertising may help cover costs and support new games — the games and tools themselves will stay free to use.</p>
</div>
<section class="related"><h2 class="sec">Play something</h2>
<div class="grid">{cards}</div></section>
"""
    return page("about", "About QuillPlay — Free Mini Games & Useful Tools",
                "QuillPlay is an independent platform of free browser mini games and useful tools: instant, private, no sign-up, and honest about how it stays free.",
                body)


def privacy_page():
    body = """
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › Privacy</nav>
<div class="page-head"><h1>🔒 Privacy Policy</h1>
<p>The short version: we do not collect your personal data.</p></div>
<div class="prose">
<h2>What we collect</h2>
<p>QuillPlay has no accounts and runs no analytics or advertising trackers today. We do not ask for your name, email, or any personal information.</p>
<h2>What stays on your device</h2>
<ul>
<li><strong>Best scores and daily streak:</strong> saved in your browser’s local storage so the games can show your records. Clearing your browser data removes them.</li>
<li><strong>Images:</strong> the image resizer and face stretcher process files locally in your browser. Images are never uploaded.</li>
<li><strong>Text:</strong> the word counter and typing test run locally. Text is never uploaded or stored by us.</li>
</ul>
<h2>Hosting logs</h2>
<p>Like almost every website, our hosting provider may keep standard technical logs (such as IP address, browser type, and pages requested) for security and reliability. We do not use these logs to identify or profile visitors.</p>
<h2>Future advertising</h2>
<p>If advertising is added in the future, this policy will be updated <em>before</em> any ad code goes live, explaining what the ad partner collects and what choices you have, including any consent controls required in your region. Ads will always be clearly labeled.</p>
<h2>Children</h2>
<p>QuillPlay is designed to be safe and simple, with no accounts, chat, or user uploads to a server. Parents and guardians should still supervise children’s internet use as they normally would.</p>
<h2>Changes</h2>
<p>If this policy changes, the new version will be posted on this page with the changes described plainly.</p>
</div>
"""
    return page("privacy", "Privacy Policy — QuillPlay",
                "QuillPlay collects no personal data: no accounts, no trackers, scores stay on your device, and images and text are processed locally in your browser.",
                body)


def not_found_page():
    body = """
<div class="hero"><h1>404 — <span class="pop">lost quill!</span></h1>
<p>That page wandered off. The games and tools are still right here:</p>
<div class="pills"><a class="pill" href="/">🏠 Home</a>
<a class="pill" href="/reaction-time-test/">⚡ Reaction test</a>
<a class="pill" href="/aim-trainer/">🎯 Aim trainer</a>
<a class="pill" href="/fullscreen-countdown-timer/">⏱️ Timer</a></div></div>
"""
    html_doc = page("404", "Page Not Found — QuillPlay",
                    "That page does not exist. Play free mini games and use useful tools on QuillPlay instead.",
                    body)
    return html_doc.replace('<meta name="robots" content="index,follow,max-image-preview:large">',
                            '<meta name="robots" content="noindex,follow">')


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#ff6b5e"/><stop offset="1" stop-color="#f5a623"/></linearGradient></defs>
<rect width="100" height="100" rx="24" fill="url(#g)"/>
<text x="50" y="70" font-size="56" text-anchor="middle">🪶</text></svg>
"""


def _png(path, w, h, pixels):
    """Minimal stdlib PNG writer (RGB rows) so builds never need Pillow."""
    import struct, zlib
    raw=b''.join(b'\x00'+bytes(pixels[y*w*3:(y+1)*w*3]) for y in range(h))
    def chunk(tag,data):
        c=struct.pack('>I',len(data))+tag+data
        return c+struct.pack('>I',zlib.crc32(tag+data)&0xffffffff)
    data=(b'\x89PNG\r\n\x1a\n'
          +chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))
          +chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b''))
    path.write_bytes(data)

_FONT={
 'A':['01110','10001','10001','11111','10001','10001','10001'],
 'C':['01110','10001','10000','10000','10000','10001','01110'],
 'E':['11111','10000','10000','11110','10000','10000','11111'],
 'F':['11111','10000','10000','11110','10000','10000','10000'],
 'I':['01110','00100','00100','00100','00100','00100','01110'],
 'J':['00111','00010','00010','00010','00010','10010','01100'],
 'M':['10001','11011','10101','10101','10001','10001','10001'],
 'N':['10001','11001','10101','10011','10001','10001','10001'],
 'P':['11110','10001','10001','11110','10000','10000','10000'],
 'Q':['01110','10001','10001','10001','10101','10010','01101'],
 'R':['11110','10001','10001','11110','10100','10010','10001'],
 'T':['11111','00100','00100','00100','00100','00100','00100'],
 'a':['00000','00000','01110','00001','01111','10001','01111'],
 'c':['00000','00000','01110','10000','10000','10001','01110'],
 'd':['00001','00001','01101','10001','10001','10001','01111'],
 'e':['00000','00000','01110','10001','11111','10000','01110'],
 'f':['00111','01001','01000','11110','01000','01000','01000'],
 'g':['00000','01111','10001','10001','01111','00001','01110'],
 'i':['00100','00000','01100','00100','00100','00100','01110'],
 'l':['01100','00100','00100','00100','00100','00100','01110'],
 'm':['00000','00000','11010','10101','10101','10101','10101'],
 'n':['00000','00000','10110','11001','10001','10001','10001'],
 'o':['00000','00000','01110','10001','10001','10001','01110'],
 'p':['00000','00000','11110','10001','11110','10000','10000'],
 'r':['00000','00000','10110','11001','10000','10000','10000'],
 's':['00000','00000','01111','10000','01110','00001','11110'],
 't':['00100','00100','01110','00100','00100','00101','00010'],
 'u':['00000','00000','10001','10001','10001','10011','01101'],
 'y':['00000','00000','10001','10001','01111','00001','01110'],
 '&':['01100','10010','10100','01000','10101','10010','01101'],
 '-':['00000','00000','00000','01110','00000','00000','00000'],
 '.':['00000','00000','00000','00000','00000','01100','01100'],
 ' ':['00000']*7,
}

def _make_images_fallback():
    def canvas(w,h,fn):
        px=bytearray(w*h*3)
        for y in range(h):
            for x in range(w):
                r,g,b=fn(x,y); i=(y*w+x)*3; px[i],px[i+1],px[i+2]=r,g,b
        return px
    def rect(px,w,x0,y0,x1,y1,color):
        for y in range(max(0,y0),min(len(px)//(w*3),y1)):
            for x in range(max(0,x0),min(w,x1)):
                i=(y*w+x)*3; px[i],px[i+1],px[i+2]=color
    def text(px,w,x,y,s,scale,color):
        cx=x
        for ch in s:
            glyph=_FONT.get(ch,_FONT[' '])
            for gy,row in enumerate(glyph):
                for gx,bit in enumerate(row):
                    if bit=='1':
                        rect(px,w,cx+gx*scale,y+gy*scale,
                             cx+(gx+1)*scale,y+(gy+1)*scale,color)
            cx+=6*scale
        return cx
    ink=(23,32,58); muted=(91,100,120)
    px=canvas(1200,630,lambda x,y:(255-int(40*x/1200),243-int(60*x/1200),226-int(30*x/1200)))
    rect(px,1200,70,70,1130,560,(255,255,255))
    rect(px,1200,110,110,210,210,(255,107,94))
    text(px,1200,136,130,'Q',9,(255,255,255))
    text(px,1200,245,126,'QuillPlay',12,ink)
    text(px,1200,112,270,'Free mini games & useful tools',5,ink)
    text(px,1200,112,345,'No sign-up. Just tap and play.',5,muted)
    x=112
    for chip in ('Reaction','Aim','Typing','Memory','Timer'):
        wdt=len(chip)*24+40
        rect(px,1200,x,445,x+wdt,512,(255,243,223))
        text(px,1200,x+20,465,chip,4,ink)
        x+=wdt+16
    _png(DIST/'assets'/'og.png',1200,630,px)
    px=canvas(512,512,lambda x,y:(255,107+int(60*y/512),94-int(50*y/512)))
    text(px,512,111,101,'Q',58,(255,255,255))
    _png(DIST/'assets'/'icon-512.png',512,512,px)

def make_images():
    if os.environ.get('QUILLPLAY_NO_PIL'):
        _make_images_fallback(); return
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        _make_images_fallback(); return

    def font(size, bold=True):
        paths = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
        for p in paths:
            if Path(p).exists():
                return ImageFont.truetype(p, size)
        return ImageFont.load_default()

    # Open Graph share image 1200x630
    img = Image.new("RGB", (1200, 630), (255, 250, 242))
    d = ImageDraw.Draw(img)
    for x in range(1200):
        t = x / 1200
        d.line([(x, 0), (x, 630)],
               fill=(int(255 - 40 * t), int(243 - 60 * t), int(226 - 30 * t)))
    d.rounded_rectangle([70, 70, 1130, 560], radius=48, fill=(255, 255, 255))
    d.rounded_rectangle([110, 110, 210, 210], radius=28, fill=(255, 107, 94))
    d.text((160, 163), "Q", font=font(64), fill=(255, 255, 255), anchor="mm")
    d.text((240, 118), "QuillPlay", font=font(84), fill=(23, 32, 58))
    d.text((112, 260), "Free mini games & useful tools", font=font(56), fill=(23, 32, 58))
    d.text((112, 340), "No sign-up. Just tap and play.", font=font(44, bold=False),
           fill=(91, 100, 120))
    chips = ["⚡ Reaction", "🎯 Aim", "⌨ Typing", "🧠 Memory", "⏱ Timer"]
    x = 112
    for chip in chips:
        label = chip.split(" ", 1)[1]
        w = int(d.textlength(label, font=font(34))) + 56
        d.rounded_rectangle([x, 440, x + w, 512], radius=36, fill=(255, 243, 223))
        d.text((x + w / 2, 456), label, font=font(34), fill=(23, 32, 58), anchor="ma")
        x += w + 18
    img.save(DIST / "assets" / "og.png", optimize=True)

    icon = Image.new("RGB", (512, 512), (255, 107, 94))
    d = ImageDraw.Draw(icon)
    for y in range(512):
        t = y / 512
        d.line([(0, y), (512, y)],
               fill=(int(255), int(107 + 60 * t), int(94 - 50 * t)))
    d.text((256, 262), "Q", font=font(300), fill=(255, 255, 255), anchor="mm")
    icon.save(DIST / "assets" / "icon-512.png", optimize=True)


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print("wrote", path.relative_to(DIST), len(content))


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "assets").mkdir(parents=True)
    write(DIST / "assets" / "style.css", CSS)
    write(DIST / "assets" / "site.js", SITE_JS)
    write(DIST / "assets" / "favicon.svg", FAVICON)
    make_images()

    pages = {
        "": homepage(),
        "reaction-time-test": reaction_page(),
        "aim-trainer": aim_page(),
        "typing-speed-test": typing_page(),
        "memory-sequence-game": memory_page(),
        "face-stretcher": stretcher_page(),
        "fullscreen-countdown-timer": timer_page(),
        "image-resizer-no-upload": image_page(),
        "word-counter": word_page(),
        "about": about_page(),
        "privacy": privacy_page(),
    }
    for slug, doc in pages.items():
        write(DIST / slug / "index.html" if slug else DIST / "index.html", doc)
    write(DIST / "404.html", not_found_page())

    urls = [""] + [i["slug"] for i in ITEMS] + ["about", "privacy"]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for slug in urls:
        loc = f"{SITE}/" if slug == "" else f"{SITE}/{slug}/"
        prio = "1.0" if slug == "" else "0.8"
        sitemap.append(f"  <url><loc>{loc}</loc><changefreq>weekly</changefreq>"
                       f"<priority>{prio}</priority></url>")
    sitemap.append("</urlset>")
    write(DIST / "sitemap.xml", "\n".join(sitemap) + "\n")
    write(DIST / "robots.txt",
          f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    write(DIST / "manifest.webmanifest", json.dumps({
        "name": "QuillPlay — Free Mini Games & Tools",
        "short_name": "QuillPlay",
        "description": TAGLINE,
        "start_url": "/",
        "display": "standalone",
        "background_color": "#fffaf2",
        "theme_color": "#ff6b5e",
        "icons": [{"src": "/assets/icon-512.png", "sizes": "512x512",
                   "type": "image/png"}],
    }, indent=2) + "\n")
    write(DIST / "vercel.json", json.dumps({
        "cleanUrls": True,
        "trailingSlash": True,
        "headers": [{
            "source": "/assets/(.*)",
            "headers": [{"key": "Cache-Control",
                         "value": "public, max-age=604800"}],
        }],
    }, indent=2) + "\n")
    total = sum(p.stat().st_size for p in DIST.rglob("*") if p.is_file())
    print(f"Built {len(pages)} pages, {total/1024:.0f} KB total, SITE={SITE}")


if __name__ == "__main__":
    main()
