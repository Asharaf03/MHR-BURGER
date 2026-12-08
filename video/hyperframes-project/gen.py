import json,os,html
OUT='/tmp/claude-0/s/413003788786/scratchpad/hf/mhr'
T=json.load(open('/tmp/claude-0/s/413003788786/scratchpad/v2/timing.json'))
WD={w['i']:w for w in T['words']}
def s(i): return WD[i]['s']
def e(i): return WD[i]['e']
HOST=round(T['total'],3); SEG=T['segStarts']; END=56.0
FONT="""@font-face{font-family:'PoppinsMHR';src:url('assets/fonts/Poppins-SemiBold.ttf');font-weight:600}
@font-face{font-family:'PoppinsMHR';src:url('assets/fonts/Poppins-ExtraBold.ttf');font-weight:800}
@font-face{font-family:'PoppinsMHR';src:url('assets/fonts/Poppins-Black.ttf');font-weight:900}"""
VARS="--blue:#2340C8;--navy:#12226E;--yellow:#FFC531;--ink:#0D1440;"
def scene(cid,css,body,js):
    return f"""<template>
  <style>
    {FONT}
    #root{{position:absolute;inset:0;font-family:'PoppinsMHR',Poppins,sans-serif;{VARS}}}
    .box{{display:inline-block;padding:10px 26px 6px;border-radius:18px;box-shadow:0 10px 24px rgba(0,0,0,.35)}}
    .shadow{{text-shadow:0 4px 0 rgba(0,0,0,.25),0 8px 22px rgba(0,0,0,.55)}}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""
def write(name,txt):
    open(os.path.join(OUT,'compositions',name),'w').write(txt)

# ---------------- HOOK (0 → 5.9) ----------------
HK=0
hook_body="""    <div id="hk-scrim" class="hk-full"></div>
    <div id="hk-pill-row" class="row" style="top:300px"><span id="hk-pill" class="pill">MHR BURGER</span></div>
    <div id="hk-l1-row" class="row" style="top:390px"><span id="hk-l1" class="big shadow">ROTI JOHN</span></div>
    <div id="hk-l2-row" class="row" style="top:560px"><span id="hk-l2" class="box big2" style="background:var(--yellow);color:var(--ink)">VIRAL N9</span></div>
    <div id="hk-l3-row" class="row" style="top:740px"><span id="hk-l3a" class="mid shadow">DATANG KE</span></div>
    <div id="hk-l4-row" class="row" style="top:830px"><span id="hk-l4" class="box big2" style="background:var(--blue);color:#fff">JELEBU!</span></div>
    <div id="hk-badge"><div class="b1">11–13</div><div class="b2">DISEMBER</div></div>"""
hook_css="""    .hk-full{position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.25) 45%,rgba(0,0,0,0) 65%)}
    .row{position:absolute;left:120px;width:768px;text-align:center}
    .row span{display:inline-block}
    .pill{font-weight:800;font-size:34px;letter-spacing:.14em;color:#fff;background:rgba(255,255,255,.16);border:2px solid rgba(255,255,255,.7);padding:8px 26px 4px;border-radius:40px}
    .big{font-weight:900;font-size:122px;line-height:1;color:#fff;letter-spacing:-.02em}
    .big2{font-weight:900;font-size:112px;line-height:1.05}
    .mid{font-weight:900;font-size:76px;color:#fff}
    #hk-badge{position:absolute;left:610px;top:1000px;width:220px;height:220px;border-radius:50%;background:var(--yellow);color:var(--ink);text-align:center;box-shadow:0 12px 30px rgba(0,0,0,.4);border:6px solid #fff}
    #hk-badge .b1{font-weight:900;font-size:62px;margin-top:52px;line-height:1}
    #hk-badge .b2{font-weight:800;font-size:28px;letter-spacing:.06em}"""
v=s(194)  # viral
d=s(199)  # datang
j=s(201)
hook_js=f"""    tl.fromTo('#hk-scrim',{{opacity:1}},{{opacity:1,duration:0.01}},0);
    tl.fromTo('#hk-pill',{{opacity:1,y:0}},{{opacity:1,y:0,duration:0.01}},0);
    tl.fromTo('#hk-l1',{{scale:1.18,opacity:1}},{{scale:1,duration:0.45,ease:'expo.out'}},0);
    tl.fromTo('#hk-l2',{{scale:2.2,rotation:-8,opacity:0}},{{scale:1,rotation:-3,opacity:1,duration:0.38,ease:'back.out(1.6)'}},{v:.3f});
    tl.fromTo('#hk-l3a',{{opacity:0,filter:'blur(8px)'}},{{opacity:1,filter:'blur(0px)',duration:0.18,ease:'power4.out'}},{d:.3f});
    tl.fromTo('#hk-l4',{{scale:2.2,rotation:6,opacity:0}},{{scale:1,rotation:2,opacity:1,duration:0.38,ease:'back.out(1.6)'}},{j-0.05:.3f});
    tl.fromTo('#hk-badge',{{scale:0,rotation:-40}},{{scale:1,rotation:12,duration:0.5,ease:'back.out(2)'}},{j+0.12:.3f});
    tl.to(['#hk-l1-row','#hk-l2-row','#hk-pill-row'],{{y:-420,opacity:0,duration:0.25,ease:'power3.in',stagger:0.03}},5.55);
    tl.to(['#hk-l3-row','#hk-l4-row','#hk-badge'],{{y:-420,opacity:0,duration:0.25,ease:'power3.in',stagger:0.03}},5.58);"""
write('hook.html',scene('hook',hook_css,hook_body,hook_js))

# ---------------- generic card css ----------------
CARD="""    .card{position:absolute;left:120px;width:768px;background:rgba(255,255,255,.96);border-radius:34px;box-shadow:0 18px 40px rgba(0,0,0,.35);color:var(--ink)}"""

# ---------------- LOCATION (start at Stadium) ----------------
L0=s(11)-0.1; L1=SEG[2]-0.05  # until 'mana orang' cut
loc_body="""    <div id="lc-card" class="card" style="top:680px;height:270px">
      <div id="lc-pin"><svg width="96" height="120" viewBox="0 0 96 120"><path d="M48 0C21.5 0 0 21.3 0 47.6 0 83.3 48 120 48 120s48-36.7 48-72.4C96 21.3 74.5 0 48 0z" fill="#2340C8"/><circle cx="48" cy="46" r="18" fill="#fff"/></svg></div>
      <div id="lc-t1">Stadium Majlis<br>Daerah Jelebu</div>
      <div id="lc-t2">Kuala Klawang, Negeri Sembilan</div>
    </div>"""
loc_css=CARD+"""
    #lc-pin{position:absolute;left:36px;top:75px}
    #lc-t1{position:absolute;left:160px;top:40px;font-weight:800;font-size:50px;line-height:1.12;color:var(--navy)}
    #lc-t2{position:absolute;left:160px;top:170px;font-weight:600;font-size:31px;color:#4a5170}"""
D=L1-L0
loc_js=f"""    tl.fromTo('#lc-card',{{x:-140,opacity:0}},{{x:0,opacity:1,duration:0.45,ease:'expo.out'}},0.0);
    tl.fromTo('#lc-pin',{{scale:0,y:-30}},{{scale:1,y:0,duration:0.45,ease:'back.out(2)'}},0.15);
    tl.fromTo('#lc-t1',{{opacity:0,filter:'blur(6px)'}},{{opacity:1,filter:'blur(0px)',duration:0.16}},0.22);
    tl.fromTo('#lc-t2',{{opacity:0,filter:'blur(6px)'}},{{opacity:1,filter:'blur(0px)',duration:0.16}},0.32);
    tl.to('#lc-card',{{x:140,opacity:0,duration:0.25,ease:'power3.in'}},{D-0.3:.3f});"""
write('location.html',scene('location',loc_css,loc_body,loc_js))

# ---------------- DATES ----------------
D0=s(39)-0.25; D1=SEG[5]-0.05
dt=[s(39)-D0,s(40)-D0,s(41)-D0]
tiles=''.join(f"""      <div id="dt-t{k}" class="tile" style="left:{129+k*260}px"><div class="tm">DIS</div><div class="tn">{n}</div></div>
""" for k,n in enumerate(['11','12','13']))
dates_body=f"""    <div id="dt-lab" class="lab">HARI BULAN</div>
{tiles}"""
dates_css="""    .lab{position:absolute;left:120px;width:768px;top:510px;text-align:center;font-weight:800;font-size:40px;letter-spacing:.2em;color:#fff;text-shadow:0 4px 16px rgba(0,0,0,.6)}
    .tile{position:absolute;top:575px;width:230px;height:250px;border-radius:30px;background:#fff;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.35);text-align:center}
    .tile .tm{background:var(--blue);color:#fff;font-weight:800;font-size:38px;letter-spacing:.12em;height:70px;line-height:76px}
    .tile .tn{font-weight:900;font-size:130px;line-height:182px;color:var(--navy)}"""
DD=D1-D0
dates_js=f"""    tl.fromTo('#dt-lab',{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,ease:'power3.out'}},0);
""" + ''.join(f"""    tl.fromTo('#dt-t{k}',{{scale:0.2,y:60,opacity:0,rotation:{[-8,4,-4][k]}}},{{scale:1,y:0,opacity:1,rotation:{[-3,1,3][k]},duration:0.42,ease:'back.out(1.7)'}},{t:.3f});
""" for k,t in enumerate(dt)) + f"""    tl.to(['#dt-t0','#dt-t1','#dt-t2','#dt-lab'],{{y:-60,opacity:0,duration:0.22,ease:'power3.in',stagger:0.04}},{DD-0.32:.3f});"""
write('dates.html',scene('dates',dates_css,dates_body,dates_js))

# ---------------- HOURS ----------------
H0=s(50)-0.2; H1=SEG[6]-0.05
hours_body="""    <div id="hr-card" class="card" style="top:530px;height:310px">
      <div id="hr-clock"><svg width="104" height="104" viewBox="0 0 150 150"><circle cx="75" cy="75" r="68" fill="#2340C8"/><circle cx="75" cy="75" r="56" fill="#fff"/>
        <g id="hr-hand-h"><rect x="71" y="40" width="8" height="38" rx="4" fill="#12226E"/></g>
        <g id="hr-hand-m"><rect x="72" y="26" width="6" height="52" rx="3" fill="#FFC531"/></g><circle cx="75" cy="75" r="7" fill="#12226E"/></svg></div>
      <div id="hr-lab">WAKTU NIAGA</div>
      <div id="hr-p1" class="hp" style="left:40px;background:var(--yellow);color:var(--ink)">3 PTG</div>
      <div id="hr-arrow"></div>
      <div id="hr-p2" class="hp" style="left:468px;background:var(--blue);color:#fff">10 MLM</div>
    </div>"""
hours_css=CARD+"""
    #hr-clock{position:absolute;left:30px;top:30px}
    #hr-hand-h,#hr-hand-m{transform-origin:75px 75px}
    #hr-lab{position:absolute;left:156px;top:60px;font-weight:800;font-size:34px;letter-spacing:.16em;color:#4a5170}
    .hp{position:absolute;top:150px;height:120px;width:260px;border-radius:26px;font-weight:900;font-size:62px;line-height:128px;text-align:center}
    #hr-arrow{position:absolute;left:316px;top:206px;width:126px;height:12px;border-radius:6px;background:var(--navy);transform-origin:0 50%}"""
HD=H1-H0
hours_js=f"""    tl.fromTo('#hr-card',{{x:-140,opacity:0}},{{x:0,opacity:1,duration:0.45,ease:'expo.out'}},0);
    tl.fromTo('#hr-lab',{{opacity:0}},{{opacity:1,duration:0.2}},0.2);
    tl.fromTo('#hr-hand-m',{{rotation:0,svgOrigin:'75 75'}},{{rotation:720,svgOrigin:'75 75',duration:{HD-0.4:.2f},ease:'none'}},0);
    tl.fromTo('#hr-hand-h',{{rotation:90,svgOrigin:'75 75'}},{{rotation:300,svgOrigin:'75 75',duration:{HD-0.4:.2f},ease:'none'}},0);
    tl.fromTo('#hr-p1',{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:'back.out(1.8)'}},{s(51)-H0:.3f});
    tl.fromTo('#hr-arrow',{{scaleX:0}},{{scaleX:1,duration:0.35,ease:'power3.out'}},{s(53)-H0:.3f});
    tl.fromTo('#hr-p2',{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:'back.out(1.8)'}},{s(54)-H0:.3f});
    tl.to('#hr-card',{{x:140,opacity:0,duration:0.25,ease:'power3.in'}},{HD-0.3:.3f});"""
write('hours.html',scene('hours',hours_css,hours_body,hours_js))

# ---------------- MENU (over sauce b-roll) ----------------
M0=s(64)-0.1; M1=SEG[8]+0.95
items=[('AYAM CRISPY',s(72)),('KAMBING',s(76)),('BIG MAC',s(81))]
rows=''.join(f"""      <div id="mn-r{k}" class="mrow" style="top:{720+k*146}px"><div class="num">{k+1}</div><div class="mt"><span class="rj">ROTI JOHN</span> <span class="nm">{n}</span></div></div>
""" for k,(n,_) in enumerate(items))
menu_body=f"""    <div id="mn-scrim"></div>
    <div id="mn-title-row"><span id="mn-n" class="shadow">3</span> <span id="mn-t" class="box">MENU</span></div>
{rows}"""
menu_css="""    #mn-scrim{position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,.45) 55%,rgba(0,0,0,0) 75%)}
    #mn-title-row{position:absolute;left:120px;top:520px;width:768px;text-align:center}
    #mn-title-row span{display:inline-block;vertical-align:middle}
    #mn-n{font-weight:900;font-size:150px;line-height:1;color:var(--yellow)}
    #mn-t{font-weight:900;font-size:120px;line-height:1.05;background:var(--blue);color:#fff}
    .mrow{position:absolute;left:120px;width:768px;height:126px;border-radius:30px;background:rgba(255,255,255,.96);box-shadow:0 14px 30px rgba(0,0,0,.35)}
    .num{position:absolute;left:16px;top:16px;width:94px;height:94px;border-radius:24px;background:var(--blue);color:#fff;font-weight:900;font-size:62px;line-height:104px;text-align:center}
    .mt{position:absolute;left:130px;top:0;line-height:130px;font-size:44px;white-space:nowrap}
    .rj{font-weight:800;color:#4a5170}
    .nm{font-weight:900;color:var(--navy)}"""
MD=M1-M0
menu_js=f"""    tl.fromTo('#mn-scrim',{{opacity:0}},{{opacity:1,duration:0.3}},0);
    tl.fromTo('#mn-n',{{scale:0.2,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:'back.out(2)'}},{s(67)-M0:.3f});
    tl.fromTo('#mn-t',{{x:120,opacity:0}},{{x:0,opacity:1,duration:0.4,ease:'expo.out'}},{s(68)-M0:.3f});
""" + ''.join(f"""    tl.fromTo('#mn-r{k}',{{x:900,opacity:0}},{{x:0,opacity:1,duration:0.45,ease:'expo.out'}},{t-M0:.3f});
""" for k,(_,t) in enumerate(items)) + f"""    tl.to(['#mn-title-row','#mn-r0','#mn-r1','#mn-r2'],{{x:-1000,duration:0.28,ease:'power3.in',stagger:0.03}},{MD-0.4:.3f});
    tl.to('#mn-scrim',{{opacity:0,duration:0.2}},{MD-0.25:.3f});"""
write('menu.html',scene('menu',menu_css,menu_body,menu_js))

# ---------------- PARKING ----------------
P0=s(135)-0.1; P1=SEG[12]-0.05
park_body="""    <div id="pk-wrap"><div id="pk-p">P</div><div id="pk-txt" data-layout-allow-overlap><div class="a">TAPAK</div><div class="b">SUPER BESAR!</div></div></div>"""
park_css="""    #pk-wrap{position:absolute;left:130px;top:690px;width:748px;height:220px;border-radius:34px;background:var(--yellow);box-shadow:0 18px 40px rgba(0,0,0,.35);border:6px solid #fff}
    #pk-p{position:absolute;left:28px;top:24px;width:160px;height:160px;border-radius:28px;background:var(--blue);color:#fff;font-weight:900;font-size:130px;line-height:176px;text-align:center}
    #pk-txt{position:absolute;left:214px;top:36px;color:var(--ink)}
    #pk-txt .a{font-weight:800;font-size:44px;line-height:1.15;letter-spacing:.14em}
    #pk-txt .b{font-weight:900;font-size:56px;line-height:1.05}"""
PD=P1-P0
park_js=f"""    tl.fromTo('#pk-wrap',{{scale:0.3,rotation:-14,opacity:0}},{{scale:1,rotation:-4,opacity:1,duration:0.5,ease:'back.out(1.8)'}},0.1);
    tl.fromTo('#pk-p',{{rotation:-90,scale:0}},{{rotation:0,scale:1,duration:0.45,ease:'back.out(2)'}},0.25);
    tl.to('#pk-wrap',{{scale:0.6,opacity:0,duration:0.22,ease:'power3.in'}},{PD-0.28:.3f});"""
write('parking.html',scene('parking',park_css,park_body,park_js))

# ---------------- SHARE ----------------
S0=s(162)-0.15; S1=SEG[15]-0.05
share_body="""    <div id="sh-btn"><div id="sh-press"><svg id="sh-ic" width="96" height="96" viewBox="0 0 24 24"><path fill="#fff" d="M14 4v4C7 9 4 14 3 19c2.5-3.5 6-5.1 11-5.1V18l7-7-7-7z"/></svg><span>SHARE</span></div></div>
"""
share_css="""    #sh-btn{position:absolute;left:184px;top:610px;width:640px;height:200px}
    #sh-press{position:absolute;inset:0;border-radius:100px;background:var(--blue);box-shadow:0 18px 40px rgba(0,0,0,.4);border:6px solid #fff;color:#fff;font-weight:900;font-size:110px;line-height:206px;text-align:center}
    #sh-ic{position:absolute;left:60px;top:50px}
    #sh-press span{margin-left:100px}
    #sh-sub{position:absolute;left:120px;width:768px;top:840px;text-align:center;font-weight:900;font-size:70px;color:var(--yellow);text-shadow:0 6px 20px rgba(0,0,0,.6)}"""
SD=S1-S0
p1=s(163)-S0; p2=s(171)-S0
share_js=f"""    tl.fromTo('#sh-btn',{{scale:0.3,opacity:0}},{{scale:1,opacity:1,duration:0.45,ease:'back.out(1.7)'}},0);
    tl.set('#sh-press',{{scale:1}},0);
    tl.set('#sh-btn',{{y:0}},0);
    tl.set('#sh-btn',{{y:-80}},{SEG[14]-S0:.3f});
    tl.to('#sh-press',{{scale:0.9,duration:0.08,ease:'power2.in'}},{p1:.3f});
    tl.to('#sh-press',{{scale:1,duration:0.3,ease:'back.out(3)'}},{p1+0.08:.3f});
    tl.to('#sh-press',{{scale:0.9,duration:0.08,ease:'power2.in'}},{p2:.3f});
    tl.to('#sh-press',{{scale:1,duration:0.3,ease:'back.out(3)'}},{p2+0.08:.3f});
    tl.to('#sh-btn',{{scale:0.6,opacity:0,duration:0.22,ease:'power3.in'}},{SD-0.3:.3f});"""
write('share.html',scene('share',share_css,share_body,share_js))

# ---------------- END CARD ----------------
E0=SEG[16]; ED=END-E0
end_body="""    <div id="ec-bg"></div>
    <div id="ec-pin" class="er" style="top:300px"><svg width="110" height="138" viewBox="0 0 96 120"><path d="M48 0C21.5 0 0 21.3 0 47.6 0 83.3 48 120 48 120s48-36.7 48-72.4C96 21.3 74.5 0 48 0z" fill="#2340C8"/><circle cx="48" cy="46" r="18" fill="#fff"/></svg></div>
    <div id="ec-s" class="er" style="top:460px">jumpa di</div>
    <div id="ec-j" class="er" style="top:530px"><span class="box" style="background:var(--blue);color:#fff">JELEBU</span></div>
    <div id="ec-d" class="er" style="top:735px">11 – 13 <small>DISEMBER</small></div>
    <div id="ec-h" class="er" style="top:850px">3 PTG – 10 MLM</div>
    <div id="ec-v" class="er" style="top:950px">Stadium Majlis Daerah Jelebu<br>Kuala Klawang</div>
    <div id="ec-b" class="er" style="top:1040px"><img src="assets/mhr-logo.png" alt="MHR Burger" style="width:270px;height:auto"></div>"""
end_css="""    #ec-bg{position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(120% 70% at 50% 40%,#ffffff 0%,#eef1fb 60%,#d9def2 100%)}
    .er{position:absolute;left:120px;width:768px;text-align:center}
    #ec-s{font-weight:600;font-size:52px;color:#3b4366}
    #ec-j span{font-weight:900;font-size:140px;line-height:1.05}
    #ec-d{font-weight:900;font-size:84px;color:var(--navy)}
    #ec-d small{font-size:56px}
    #ec-h{font-weight:800;font-size:64px;color:var(--blue)}
    #ec-v{font-weight:600;font-size:36px;line-height:1.3;color:#4a5170}
    #ec-b{font-weight:800;font-size:40px;line-height:1.25;color:var(--navy)}
    #ec-b span{font-weight:900;color:var(--blue)}"""
jl=0.45
end_js=f"""    tl.fromTo('#ec-bg',{{yPercent:100}},{{yPercent:0,duration:0.4,ease:'power3.out'}},0);
    tl.fromTo('#ec-pin',{{y:-60,opacity:0}},{{y:0,opacity:1,duration:0.45,ease:'back.out(2)'}},0.25);
    tl.fromTo('#ec-s',{{opacity:0,filter:'blur(6px)'}},{{opacity:1,filter:'blur(0px)',duration:0.16}},0.35);
    tl.fromTo('#ec-j',{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:'back.out(1.6)'}},{jl:.2f});
    tl.fromTo('#ec-d',{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.45,ease:'expo.out'}},0.75);
    tl.fromTo('#ec-h',{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.45,ease:'expo.out'}},0.9);
    tl.fromTo('#ec-v',{{opacity:0}},{{opacity:1,duration:0.3}},1.05);
    tl.fromTo('#ec-b',{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.5,ease:'back.out(1.8)'}},1.2);"""
write('endcard.html',scene('endcard',end_css,end_body,end_js))

# ---------------- CAPTIONS ----------------
G=[ # (lead [(idx,text)], key [(idx,TEXT,style)])
 ([(0,"assalamualaikum")],[(1,"ORANG",'w'),(2,"JELEBU",'b')]),
 ([(4,"hari ni")],[(6,"ALHAMDULILLAH",'w')]),
 ([(7,"aku dah"),(9,"sampai dekat")],[(11,"STADIUM",'b')]),
 ([(20,"mana orang")],[(22,"JELEBU?",'b')]),
 ([(23,"hari ni"),(25,"aku datang,"),(27,"aku nak")],[(29,"TENGOK",'w'),(30,"TAPAK",'b')]),
 ([(31,"sebab")],[(32,"APA?",'w')]),
 ([(34,"kita akan berada kat sini")],[]),
 ([(47,"kita berada daripada"),(50,"pukul")],[]),
 ([(58,"orang jelebu,"),(60,"tunggu")],[(62,"APA LAGI?",'w')]),
 ([(86,"bila orang jelebu"),(89,"dah panggil")],[(91,"BANG",'w'),(92,"DATANG!",'b')]),
 ([(94,"datang")],[(95,"KUALA KLAWANG",'b')]),
 ([],[(100,"AKU",'w'),(101,"DATANG!",'b')]),
 ([(119,"majlis daerah jelebu"),(122,"bagi aku")],[(124,"DUDUK",'w'),(125,"KAT SINI",'b')]),
 ([(132,"sebesar-besar")],[(134,"TAPAK",'w'),(135,"PARKING",'b')]),
 ([(137,"dia bagi kita")],[(140,"PAKAI",'b')]),
 ([(142,"jumpa nanti")],[(144,"ORANG",'w'),(145,"JELEBU",'b')]),
 ([(146,"kita akan berada kat sini")],[(151,"11,",'b'),(152,"12",'b'),(153,"&",'w'),(154,"13",'b'),(155,"HB",'w')]),
 ([(160,"orang jelebu,"),(162,"tolong")],[(163,"SHARE",'w')]),
 ([(164,"video live ni")],[]),
 ([(170,"tolong share")],[(172,"RAMAI-RAMAI",'b')]),
 ([(178,"biar semua orang"),(181,"tahu yang")],[(183,"KITA",'w'),(185,"DATANG",'b')]),
]
groups=[]
for k,(lead,key) in enumerate(G):
    idx=[i for i,_ in lead]+[i for i,*_ in key]
    st=min(s(i) for i in idx)-0.08; en=max(e(i) for i in idx)
    groups.append([st,en,lead,key])
for k,g in enumerate(groups):
    nxt=groups[k+1][0] if k+1<len(groups) else E0
    g[1]=min(nxt-0.02, g[1]+0.7) if nxt-g[1]<1.5 else g[1]+0.5
    g[1]=min(g[1],E0)
cap_body=[];cap_js=[]
for k,(st,en,lead,key) in enumerate(groups):
    ls=' '.join(f'<span id="cl{k}_{n}" class="lw">{html.escape(t)}</span>' for n,(i,t) in enumerate(lead))
    ks=' '.join(f'<span id="ck{k}_{n}" class="kw {"kb" if sty=="b" else "kwt"}">{html.escape(t)}</span>' for n,(i,t,sty) in enumerate(key))
    chars=sum(len(t) for _,t,_ in key); nb=sum(1 for *_,st in key if st=='b'); ng=max(0,len(key)-1)
    fs=118 if not key else min(118,int(720/(chars*0.74+nb*0.5+ng*0.3)))
    cap_body.append(f'    <div id="cg{k}" class="cg"><div class="lead">{ls}</div><div class="key" style="font-size:{fs}px">{ks}</div></div>')
    cap_js.append(f"    tl.set('#cg{k}',{{opacity:1,visibility:'visible'}},{st:.3f});")
    for n,(i,t) in enumerate(lead):
        cap_js.append(f"    tl.fromTo('#cl{k}_{n}',{{opacity:0,filter:'blur(6px)'}},{{opacity:1,filter:'blur(0px)',duration:0.13,ease:'power4.out'}},{max(st,s(i)-0.05):.3f});")
    for n,(i,t,sty) in enumerate(key):
        cap_js.append(f"    tl.fromTo('#ck{k}_{n}',{{opacity:0,scale:1.45}},{{opacity:1,scale:1,duration:0.2,ease:'back.out(2.2)'}},{s(i)-0.03:.3f});")
    cap_js.append(f"    tl.to('#cg{k}',{{opacity:0,duration:0.12,ease:'power2.in'}},{en-0.12:.3f});")
    cap_js.append(f"    tl.set('#cg{k}',{{opacity:0,visibility:'hidden'}},{en:.3f});")
cap_css="""    #cap-scrim{position:absolute;left:0;top:0;width:1080px;height:760px;background:linear-gradient(180deg,rgba(0,0,0,.42) 0%,rgba(0,0,0,.18) 55%,rgba(0,0,0,0) 100%)}
    .cg{position:absolute;left:120px;top:300px;width:768px;text-align:center;opacity:0;visibility:hidden;overflow:visible}
    .lead{font-weight:600;font-size:44px;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.8),0 0 18px rgba(0,0,0,.5);height:66px}
    .key{font-weight:900;line-height:1.1;margin-top:6px;white-space:nowrap}
    .kw{display:inline-block;color:#fff}
    .kwt{text-shadow:0 5px 0 rgba(0,0,0,.25),0 8px 24px rgba(0,0,0,.6)}
    .kb{background:var(--blue);padding:4px 24px 0;border-radius:18px;box-shadow:0 10px 24px rgba(0,0,0,.35)}"""
cap_body.insert(0,'    <div id="cap-scrim"></div>')
cap_js.insert(0,f"    tl.fromTo('#cap-scrim',{{opacity:0}},{{opacity:1,duration:0.3}},{SEG[1]-0.1:.3f});")
cap_js.append(f"    tl.to('#cap-scrim',{{opacity:0,duration:0.2}},{E0:.3f});")
write('captions.html',scene('captions',cap_css,'\n'.join(cap_body),'\n'.join(cap_js)))

# ---------------- ROOT ----------------
def host(cid,st,en,track,kind='graphics',z=10):
    return f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{st:.3f}" data-duration="{en-st:.3f}" data-track-index="{track}" data-track-kind="{kind}" data-width="1080" data-height="1920" style="z-index:{z}"></div>'
SAU0=s(64)-0.1; SAU1=SEG[8]+0.95
sfx=[]  # (id,file,visual_time,peak,vol,media_start)
DUR={'crickets.mp3':4.075,'piano-sting.mp3':1.776,'clown-honk.mp3':1.632,'drumroll.mp3':1.75,'crowd-cheer.mp3':7.728,'kids-wow.mp3':1.541,'record-scratch.mp3':1.92,'boing.mp3':0.81,'click-soft.mp3':0.366,'click.mp3':0.366,'impact-bass-1.mp3':2.116,'impact-bass-2.mp3':2.592,'pop.mp3':0.72,'sparkle.mp3':1.802,'whoosh-cinematic.mp3':5.544,'whoosh-short.mp3':0.575,'whoosh.mp3':0.575}
lanes=[]
def fx(id,f,t,peak,vol,ms=0.0,du=None,fade=0):
    st=max(0,t-peak+ms+1/30); du=(DUR[f]-ms) if du is None else du
    if f=='whoosh-cinematic.mp3': du=min(du,2.0)
    ln=0
    while ln<len(lanes) and lanes[ln]>st: ln+=1
    if ln==len(lanes): lanes.append(0)
    lanes[ln]=st+du
    sfx.append(f'      <audio id="{id}" class="clip" src="assets/sfx/{f}" data-start="{st:.3f}" data-duration="{du:.3f}" data-media-start="{ms:.3f}" data-track-index="{6+ln}" data-volume="{vol}"'+(f' data-fade-out="{fade}"' if fade else '')+'></audio>')
fx('fx-hook-hit','impact-bass-1.mp3',0.07,0.073,0.3,0.04)
fx('fx-viral','whoosh-short.mp3',s(194),0.162,0.45)
fx('fx-jelebu','pop.mp3',s(201)+0.05,0.12,0.7)
fx('fx-badge','sparkle.mp3',s(201)+0.3,0.027,0.25)
fx('fx-whip1','whoosh-cinematic.mp3',5.72,2.503,0.35,1.9)
fx('fx-loc','whoosh.mp3',L0+0.15,0.162,0.4)
fx('fx-locpin','pop.mp3',L0+0.35,0.12,0.55)
for k,t in enumerate(dt): fx(f'fx-date{k}',['pop.mp3','click-soft.mp3','pop.mp3'][k],D0+t+0.15,[0.12,0.073,0.12][k],[0.6,0.9,0.6][k])
fx('fx-hr1','pop.mp3',s(51)+0.12,0.12,0.6)
fx('fx-hr2','click-soft.mp3',s(54)+0.12,0.073,0.9)
fx('fx-saucein','whoosh-short.mp3',SAU0+0.12,0.162,0.4)
for k,(_,t) in enumerate(items): fx(f'fx-menu{k}',['pop.mp3','click-soft.mp3','pop.mp3'][k],t+0.15,[0.12,0.073,0.12][k],[0.6,0.9,0.6][k])
fx('fx-sauceout','whoosh.mp3',SAU1-0.15,0.162,0.4)
fx('fx-park','boing.mp3',P0+0.3,0.04,2.6)
fx('fx-wow','kids-wow.mp3',s(135)+0.05,0.342,1.2)
fx('fx-share1','click.mp3',S0+p1+0.05,0.073,0.9)
fx('fx-share2','click.mp3',S0+p2+0.05,0.073,0.9)
fx('fx-endwhip','whoosh.mp3',E0+0.15,0.162,0.45)
fx('fx-endhit','impact-bass-2.mp3',E0+jl+0.2,1.986,0.22)
# ---------------- FUNNY BEATS ----------------
A0,A1=SEG[2],SEG[3]            # "mana orang Jelebu?"  -> CCTV
B0,B1=s(31)-0.04,SEG[4]        # "sebab apa?"          -> dramatic B&W
C0=s(62)                        # "tunggu apa lagi?"   -> shake + honk
X0,X1=SEG[9],SEG[10]           # "aku datang!"         -> epic glow
fx('fx-scratch','record-scratch.mp3',A0+0.02,0.75,0.3,0.6)
fx('fx-crickets','crickets.mp3',A0+0.35,0.0,0.45,0.0,du=A1-A0-0.1,fade=0.3)
fx('fx-piano','piano-sting.mp3',B0+0.04,0.051,2.4)
fx('fx-honk','clown-honk.mp3',s(63),0.31,1.6)
fx('fx-drum','drumroll.mp3',X0-0.02,1.70,0.35,0.0)
fx('fx-cheer','crowd-cheer.mp3',X0+0.05,1.4,0.45,1.4,du=1.9,fade=0.6)
cctv_body="""    <div id="cc-frame"></div>
    <div id="cc-rec"><span id="cc-dot"></span>REC</div>
    <div id="cc-cam">CAM 01 · JELEBU</div>
    <div id="cc-find">MENCARI ORANG JELEBU...</div>"""
cctv_css="""    #cc-frame{position:absolute;left:120px;top:540px;width:768px;height:860px;border:5px solid rgba(255,255,255,.85);border-radius:10px}
    #cc-rec{position:absolute;left:150px;top:565px;font-family:'PoppinsMHR';font-weight:800;font-size:44px;color:#fff;text-shadow:0 2px 6px #000}
    #cc-dot{display:inline-block;width:30px;height:30px;border-radius:50%;background:#ff2b2b;margin-right:14px;vertical-align:2px}
    #cc-cam{position:absolute;left:150px;top:1330px;font-weight:800;font-size:34px;color:#fff;text-shadow:0 2px 6px #000}
    #cc-time{position:absolute;left:540px;top:1330px;width:320px;text-align:right;font-weight:600;font-size:34px;color:#fff;text-shadow:0 2px 6px #000}
    #cc-find{position:absolute;left:120px;top:1190px;width:768px;text-align:center;font-weight:900;font-size:50px;color:#7CFF6B;text-shadow:0 3px 10px #000}"""
AD=A1-A0
cctv_js=f"""    tl.fromTo('#cc-frame',{{scale:1.15,opacity:0}},{{scale:1,opacity:1,duration:0.18,ease:'power4.out'}},0);
    tl.fromTo(['#cc-rec','#cc-cam'],{{opacity:0}},{{opacity:1,duration:0.1}},0.05);
    tl.fromTo('#cc-dot',{{opacity:1}},{{opacity:0.1,duration:0.25,ease:'steps(1)',repeat:3,yoyo:true}},0.1);
    tl.fromTo('#cc-find',{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.2,ease:'expo.out'}},0.04);"""
write('cctv.html',scene('cctv',cctv_css,cctv_body,cctv_js))
q_body="""    <div id="q1" class="q" style="left:190px;top:600px">?</div>
    <div id="q2" class="q" style="left:470px;top:520px;font-size:230px">?</div>
    <div id="q3" class="q" style="left:740px;top:620px">?</div>"""
q_css="""    .q{position:absolute;font-weight:900;font-size:180px;color:var(--yellow);text-shadow:0 8px 0 #000,0 0 30px rgba(0,0,0,.6)}"""
BD=B1-B0
q_js="".join(f"""    tl.fromTo('#q{k+1}',{{scale:0,rotation:{r}}},{{scale:1,rotation:{r//3},duration:0.3,ease:'back.out(3)'}},{0.08+k*0.09:.2f});
""" for k,r in enumerate([-40,10,40]))
write('dramatic.html',scene('dramatic',q_css,q_body,q_js))
lines=''.join(f'<rect x="537" y="-240" width="{6+(k%3)*5}" height="900" fill="#0D1440" opacity="{0.22+0.1*(k%3)}" transform="rotate({k*360/36} 540 960)"/>' for k in range(36))
sp_body=f"""    <div id="sp-flash"></div>
    <svg id="sp-lines" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">{lines}</svg>"""
sp_css="""    #sp-flash{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#fff}
    #sp-lines{transform-origin:540px 960px}"""
DD2=X1-X0
sp_js=f"""    tl.fromTo('#sp-flash',{{opacity:0.85}},{{opacity:0,duration:0.25,ease:'power2.out'}},0);
    tl.fromTo('#sp-lines',{{opacity:0,scale:1.6,rotation:0}},{{opacity:1,scale:1,rotation:8,duration:0.3,ease:'expo.out'}},0);
    tl.to('#sp-lines',{{rotation:20,duration:{DD2-0.45:.2f},ease:'none'}},0.3);
    tl.to('#sp-lines',{{opacity:0,duration:0.15}},{DD2-0.15:.2f});"""
write('speedlines.html',scene('speedlines',sp_css,sp_body,sp_js))
zoom=[]
for k,t in enumerate(SEG):
    sc=1.0 if k%2==1 else 1.14
    zoom.append(f"      tl.set(['#cam','#cam2'],{{scale:{sc}}},{t:.3f});")
root=f"""<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/js/gsap.min.js"></script>
    <style>
      {FONT}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:1080px; height:1920px; overflow:hidden; background:#000; }}
      #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:'PoppinsMHR',Poppins,sans-serif; }}
      .full {{ position:absolute; left:0; top:0; width:1080px; height:1920px; }}
      .full video {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; }}
      #cam, #cam2 {{ transform-origin:50% 52%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="cam" class="full" style="z-index:1">
        <video id="host" class="clip" src="assets/video/host.mp4" data-start="0" data-duration="{HOST:.3f}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>
        <video id="fx-cctv" class="clip" src="assets/video/host.mp4" data-start="{A0:.3f}" data-duration="{A1-A0:.3f}" data-media-start="{A0:.3f}" data-track-index="1" muted playsinline style="z-index:2"></video>
        <video id="fx-drama" class="clip" src="assets/video/host.mp4" data-start="{B0:.3f}" data-duration="{B1-B0:.3f}" data-media-start="{B0:.3f}" data-track-index="1" muted playsinline style="z-index:2"></video>
        <video id="fx-epic" class="clip" src="assets/video/host.mp4" data-start="{X0:.3f}" data-duration="{X1-X0:.3f}" data-media-start="{X0:.3f}" data-track-index="1" muted playsinline style="z-index:2"></video>
      </div>
      <div id="cheese-wrap" class="full" style="z-index:2">
        <video id="cheese" class="clip" src="assets/video/cheese.mp4" data-start="0" data-duration="5.900" data-media-start="1.0" data-track-index="1" muted playsinline></video>
      </div>
      <div id="sauce-wrap" class="full" style="z-index:3">
        <video id="sauce" class="clip" src="assets/video/sauce.mp4" data-start="{SAU0:.3f}" data-duration="{SAU1-SAU0:.3f}" data-media-start="5.5" data-track-index="1" muted playsinline></video>
      </div>
      <div id="cut-wrap" class="full" style="z-index:12">
        <div id="cam2" class="full">
          <video id="hostcut" class="clip" src="assets/video/host_cut.webm" data-start="0" data-duration="{HOST:.3f}" data-media-start="0" data-track-index="4" muted playsinline data-layout-allow-occlusion></video>
        </div>
      </div>
      <div id="logo-wrap" style="position:absolute;left:858px;top:112px;width:190px;z-index:16">
        <img id="logo" class="clip" src="assets/mhr-logo.png" alt="MHR Burger" data-start="0" data-duration="{E0:.3f}" data-track-index="5" style="position:relative;width:190px;height:auto">
      </div>
{host('cctv',A0,A1,3,z=11)}
{host('dramatic',B0,B1,3,z=11)}
{host('speedlines',X0,X1,3,z=11)}
{host('hook',0,5.9,2)}
{host('location',L0,L1,2)}
{host('dates',D0,D1,2)}
{host('hours',H0,H1,2)}
{host('menu',M0,M1,2)}
{host('parking',P0,P1,2)}
{host('share',S0,S1,2)}
{host('endcard',E0,END,2,z=20)}
{host('captions',0,END,3,'captions',z=15)}
{chr(10).join(sfx)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo('#cheese-wrap',{{scale:1.12}},{{scale:1.0,duration:5.6,ease:'power1.out'}},0);
      tl.to('#cheese-wrap',{{yPercent:-100,duration:0.28,ease:'power3.in'}},5.55);
      tl.fromTo('#sauce-wrap',{{xPercent:100}},{{xPercent:0,duration:0.35,ease:'power3.out'}},{SAU0:.3f});
      tl.to('#sauce-wrap',{{xPercent:-100,duration:0.3,ease:'power3.in'}},{SAU1-0.3:.3f});
{chr(10).join(zoom)}
      tl.fromTo('#logo-wrap',{{scale:0.4,rotation:-12,opacity:0}},{{scale:1,rotation:0,opacity:1,duration:0.5,ease:'back.out(2)'}},0.25);
      tl.set('#cut-wrap',{{opacity:0}},0);
      tl.set('#cut-wrap',{{opacity:0}},{A0:.3f}); tl.set('#cut-wrap',{{opacity:1}},{A1:.3f});
      tl.set('#cut-wrap',{{opacity:0}},{B0:.3f}); tl.set('#cut-wrap',{{opacity:1}},{B1:.3f});
      tl.set('#cut-wrap',{{opacity:0}},{X0:.3f}); tl.set('#cut-wrap',{{opacity:1}},{X1:.3f});
      tl.fromTo(['#cam','#cam2'],{{scale:1.0}},{{scale:1.42,duration:0.22,ease:'expo.out'}},{B0:.3f});
      tl.fromTo(['#cam','#cam2'],{{scale:1.0}},{{scale:1.22,duration:0.3,ease:'expo.out'}},{X0:.3f});
      tl.fromTo(['#cam','#cam2'],{{x:0}},{{x:22,duration:0.05,ease:'none',repeat:7,yoyo:true}},{C0:.3f});
      tl.set(['#cam','#cam2'],{{x:0}},{C0+0.4:.3f});
      tl.set('#cut-wrap',{{opacity:1}},5.86);
      tl.set('#cut-wrap',{{opacity:0}},{SAU0:.3f});
      tl.set('#cut-wrap',{{opacity:1}},{SAU1:.3f});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(OUT,'index.html'),'w').write(root)
print('ok',HOST,SEG)

# ---------------- grading on the funny-beat clips (via HyperFrames media-treatment) ----------------
import subprocess
HF='/root/.claude/skills/hyperframes/scripts/plugin-cli.mjs'
GR={'#fx-cctv':'{"adjust":{"saturation":-0.85,"contrast":0.25},"effects":{"scanlines":0.45,"scanlineCount":0.17,"scanlineSoftness":1,"crtCurvature":0.25},"details":{"vignette":0.35,"grain":0.3}}',
    '#fx-drama':'{"adjust":{"saturation":-1,"contrast":0.5,"exposure":-0.08},"details":{"vignette":0.65,"grain":0.25}}',
    '#fx-epic':'{"adjust":{"saturation":0.5,"contrast":0.3,"exposure":-0.15,"highlights":-0.4,"temperature":0.12},"effects":{"chromaticAberration":0.3,"bloom":0.25,"bloomRadius":10},"details":{"vignette":0.45}}'}
for sel,g in GR.items():
    subprocess.run(['node',HF,'media-treatment','--selector',sel,'--grading',g,'--apply','--json'],cwd=OUT,check=True,capture_output=True)
print('graded')
