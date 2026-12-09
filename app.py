"""
Wedding Invitation Website — Render deployment version.

Run locally with: python app.py
For production, Render starts this app with Gunicorn.
The local address above works only on the device running this program.
"""

from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#21090e">
<title>Wedding Invitation</title>
<style>
:root{--gold:#d9b77c;--cream:#fff4df}
*{box-sizing:border-box}
body{margin:0;min-height:100vh;color:var(--cream);background:radial-gradient(ellipse at 50% 5%,#693b26 0,#32121a 36%,#16070b 78%);font-family:Georgia,serif}
.page{min-height:100vh;display:grid;grid-template-columns:minmax(290px,370px) minmax(0,1fr);gap:24px;padding:24px;max-width:1420px;margin:auto;align-items:start}
.editor{position:sticky;top:24px;padding:24px;border:1px solid #765039;border-radius:18px;background:linear-gradient(150deg,#39141c,#1e080e);box-shadow:0 16px 45px #0006;font-family:Arial,sans-serif}
.brand{font-size:11px;letter-spacing:3px;color:var(--gold);text-transform:uppercase}
.editor h1{margin:9px 0 8px;font:normal 27px Georgia,serif;color:var(--cream)}
.help{font-size:13px;color:#d4bca0;line-height:1.55;margin:0 0 20px}
.field{margin:13px 0}
label{display:block;font-size:12px;color:#e8d5b9;margin-bottom:7px}
input{display:block;width:100%;padding:12px 13px;border:1px solid #795b45;border-radius:9px;color:#fff4df;background:#1a080d;font:15px Arial,sans-serif;outline:none}
input:focus{border-color:var(--gold)}
.actions{display:flex;gap:9px;flex-wrap:wrap;margin-top:20px}
button{border:1px solid var(--gold);border-radius:9px;padding:12px 15px;cursor:pointer;font:600 13px Arial,sans-serif}
.primary{background:var(--gold);color:#281016}.secondary{background:transparent;color:var(--gold)}
.tip{font-size:11px;line-height:1.5;color:#c5aa8c;margin:16px 0 0}
.invitation{max-width:900px;min-height:820px;margin:0 auto;position:relative;overflow:hidden;padding:76px 30px 45px;text-align:center;border:1px solid #bd9662;outline:1px solid #bd966255;outline-offset:-12px;background:radial-gradient(ellipse at 50% 20%,#83512f88 0,transparent 34%),radial-gradient(ellipse at 50% 100%,#5c261e88 0,transparent 42%),linear-gradient(180deg,#3a121a 0%,#21090f 60%,#351018 100%);box-shadow:0 25px 70px #0008}
.content{position:relative;z-index:1}
.preline{font-size:17px;font-style:italic;color:#e8cfaa}
.names{font-size:clamp(48px,7vw,88px);font-weight:normal;line-height:1.08;margin:58px 0 28px;color:var(--cream);text-shadow:0 4px 25px #d8ad6d55}
.amp{font-style:italic;color:var(--gold)}
.subtitle{font:12px Arial,sans-serif;letter-spacing:6px;color:#f0dfc5;margin-bottom:26px}
.date-line{font-size:clamp(17px,2vw,23px);font-style:italic;color:#e5c99f;line-height:1.9}
.place{font-size:18px;color:#e5c99f;font-style:italic}
.gold-rule{height:1px;width:100px;background:var(--gold);margin:37px auto}
.invite-copy{font-size:18px;line-height:1.7;color:#f2dfc2;font-style:italic}
.countdown-title{font:11px Arial,sans-serif;letter-spacing:4px;color:var(--gold);margin:39px 0 14px}
.countdown{display:flex;gap:10px;justify-content:center;max-width:540px;margin:auto}
.unit{flex:1;min-width:0;border:1px solid #96704e;border-radius:9px;padding:15px 5px;background:#230a10aa}
.value{display:block;font-size:clamp(25px,4vw,43px);color:var(--cream);font-variant-numeric:tabular-nums}
.unit small{display:block;margin-top:7px;font:9px Arial,sans-serif;letter-spacing:2px;color:#d9bd96}
.footer{margin-top:47px;font:11px Arial,sans-serif;letter-spacing:5px;color:#d9bd96}
.flourish{color:#cda66e;font-size:22px;letter-spacing:12px;margin:20px 0}
@media(max-width:850px){.page{grid-template-columns:1fr;padding:14px;gap:16px}.editor{position:static}.invitation{min-height:760px;padding:62px 22px 38px}.names{margin:47px 0 25px}}
@media(max-width:420px){.invitation{min-height:700px;padding:52px 16px 30px}.subtitle{letter-spacing:4px}.countdown{gap:5px}.unit{padding:12px 2px}.unit small{letter-spacing:1px;font-size:8px}}
@media print{body{background:#fff}.page{display:block;padding:0;max-width:none}.editor{display:none}.invitation{max-width:none;min-height:100vh;border:0;outline:0;box-shadow:none;print-color-adjust:exact;-webkit-print-color-adjust:exact}}
</style>
</head>
<body>
<div class="page">
<aside class="editor">
<div class="brand">Golden Invite Studio</div><h1>Create your invitation</h1>
<p class="help">Enter your wedding details. The invitation preview updates as you type.</p>
<div class="field"><label for="nameOne">FIRST NAME</label><input id="nameOne" value="Yousef" maxlength="32"></div>
<div class="field"><label for="nameTwo">SECOND NAME</label><input id="nameTwo" value="Maria" maxlength="32"></div>
<div class="field"><label for="weddingDate">WEDDING DATE</label><input id="weddingDate" type="date" value="2027-02-27"></div>
<div class="field"><label for="weddingTime">WEDDING TIME</label><input id="weddingTime" type="time" value="19:00"></div>
<div class="field"><label for="venue">VENUE / PLACE</label><input id="venue" value="The Ritz Jordan, Amman" maxlength="90"></div>
<div class="field"><label for="openingLine">OPENING LINE</label><input id="openingLine" value="Together with their families" maxlength="90"></div>
<div class="actions"><button class="primary" onclick="window.print()">Print / Save PDF</button><button class="secondary" onclick="resetForm()">Reset example</button></div>
<p class="tip">On your phone, open this website in Chrome. Use Print / Save PDF to save your invitation.</p>
</aside>
<main>
<section class="invitation" aria-label="Wedding invitation preview"><div class="content">
<div class="preline" id="previewOpening">Together with their families</div>
<div class="names"><span id="previewOne">Yousef</span> <span class="amp">&amp;</span><br><span id="previewTwo">Maria</span></div>
<div class="subtitle">ARE GETTING MARRIED</div>
<div class="date-line" id="previewDate">27 February 2027</div>
<div class="place"><span id="previewTime">7:00 PM</span> — <span id="previewVenue">The Ritz Jordan, Amman</span></div>
<div class="flourish">✧ ✦ ✧</div><div class="gold-rule"></div>
<div class="invite-copy">We would be delighted to celebrate<br>our special day with you.</div>
<div class="countdown-title">THE COUNTDOWN BEGINS</div>
<div class="countdown" aria-live="polite">
<div class="unit"><span class="value" id="days">—</span><small>DAYS</small></div>
<div class="unit"><span class="value" id="hours">—</span><small>HOURS</small></div>
<div class="unit"><span class="value" id="minutes">—</span><small>MINUTES</small></div>
<div class="unit"><span class="value" id="seconds">—</span><small>SECONDS</small></div>
</div>
<div class="footer">THE BIG DAY IS COMING</div>
</div></section>
</main>
</div>
<script>
const ids=["nameOne","nameTwo","weddingDate","weddingTime","venue","openingLine"],$=id=>document.getElementById(id);
function updatePreview(){
$("previewOne").textContent=$("nameOne").value.trim()||"Name";
$("previewTwo").textContent=$("nameTwo").value.trim()||"Name";
$("previewOpening").textContent=$("openingLine").value.trim()||"Together with their families";
const date=$("weddingDate").value;
$("previewDate").textContent=date?new Date(date+"T12:00:00").toLocaleDateString("en-GB",{day:"2-digit",month:"long",year:"numeric"}):"Date to be announced";
const t=$("weddingTime").value;
if(t){let [h,m]=t.split(":").map(Number),d=new Date();d.setHours(h,m,0,0);$("previewTime").textContent=d.toLocaleTimeString("en-US",{hour:"numeric",minute:"2-digit"});}else $("previewTime").textContent="Time to be announced";
$("previewVenue").textContent=$("venue").value.trim()||"Wedding venue";updateCountdown();
}
function updateCountdown(){
const date=$("weddingDate").value;if(!date){["days","hours","minutes","seconds"].forEach(x=>$(x).textContent="—");return;}
const [y,m,d]=date.split("-").map(Number),[h,mi]=$("weddingTime").value||"00:00".split(":").map(Number);
let diff=Math.max(0,new Date(y,m-1,d,h,mi).getTime()-Date.now());
const days=Math.floor(diff/86400000);diff%=86400000;const hours=Math.floor(diff/3600000);diff%=3600000;const minutes=Math.floor(diff/60000);diff%=60000;
$("days").textContent=days;$("hours").textContent=hours;$("minutes").textContent=minutes;$("seconds").textContent=Math.floor(diff/1000);
}
function resetForm(){const v={nameOne:"Yousef",nameTwo:"Maria",weddingDate:"2027-02-27",weddingTime:"19:00",venue:"The Ritz Jordan, Amman",openingLine:"Together with their families"};Object.entries(v).forEach(([k,x])=>$(k).value=x);updatePreview();}
ids.forEach(id=>$(id).addEventListener("input",updatePreview));updatePreview();setInterval(updateCountdown,1000);
</script>
</body></html>"""

@app.get("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)), debug=False)
