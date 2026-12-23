import html, json
EMAIL = "sayyedmirwais@gmail.com"
GH = "sayyedmirwais"
THM = "https://tryhackme.com/p/sayyedmirwais"
R = "https://tryhackme.com/room/"
cats = [
 ("SIEM & Splunk", "Searching logs and investigating incidents in Splunk and Elastic.", [
  ("Splunk: The Basics","splunk101","Navigate Splunk and run first searches over event data."),
  ("Investigating with Splunk","investigatingwithsplunk","Hunt through Windows event logs with SPL to answer incident questions."),
  ("Incident Handling With Splunk","splunk201","Work a full intrusion across the kill chain using Splunk searches."),
  ("Elastic Stack: The Basics","investigatingwithelk101","Query and visualise logs with Elasticsearch and Kibana."),
  ("Introduction to SIEM","introtosiem","How a SIEM collects, normalises and alerts on log data."),
  ("Benign","benign","Investigate suspicious process activity in a SIEM."),
  ("Introduction to SOAR","soar","Automating SOC response with playbooks."),
  ("Introduction to EDR","introductiontoedrs","Endpoint detection and response concepts and telemetry."),
 ]),
 ("Phishing Analysis", "Taking apart suspicious email and tracing the sender.", [
  ("Phishing Analysis Fundamentals","phishingemails1tryoe","Anatomy of a phishing email and its warning signs."),
  ("Phishing Analysis Tools","phishingemails3tryoe","Header analysis, URL and attachment inspection tools."),
  ("Phishing Emails in Action","phishingemails2rytmuv","Real-world phishing samples and how they work."),
  ("Phishing Prevention","phishingemails4gkxh","Email security controls: SPF, DKIM, DMARC and filtering."),
  ("The Greenholt Phish","phishingemails5fgjlzxc","Hands-on investigation of a phishing email."),
  ("Snapped Phish-ing Line","snappedphishingline","End-to-end phishing investigation challenge."),
 ]),
 ("Network Analysis", "Reading traffic and finding what does not belong.", [
  ("Introductory Networking","introtonetworking","OSI and TCP/IP models, addressing and core protocols."),
  ("Network Traffic Basics","networktrafficbasics","What network traffic analysis is and how to collect it."),
  ("Wireshark: The Basics","wiresharkthebasics","Inspect packets and protocols in Wireshark."),
  ("ItsyBitsy","itsybitsy","Hunt for suspicious beaconing in logs."),
 ]),
 ("Threat Frameworks & Incident Response", "Common language for describing attacks and responding to them.", [
  ("MITRE","mitre","Map attacker behaviour with ATT&CK."),
  ("Pyramid Of Pain","pyramidofpainax","Which indicators hurt an attacker most to change."),
  ("Cyber Kill Chain","cyberkillchainzmt","Stages of an intrusion from recon to objectives."),
  ("Unified Kill Chain","unifiedkillchain","A fuller model of an attack's path."),
  ("Eviction","eviction","Threat-intelligence-led response scenario."),
  ("Summit","summit","Detection-engineering challenge: block malware by raising the attacker's cost."),
 ]),
 ("SOC Operations", "How a security operations centre actually works day to day.", [
  ("Security Analyst Intro","securityanalystintroda","A day in the life of a SOC analyst."),
  ("SOC Role in Blue Team","socroleinblueteam","Where the SOC fits in an organisation's defence."),
  ("SOC L1 Alert Triage","socl1alerttriage","Prioritise and classify incoming alerts."),
  ("SOC L1 Alert Reporting","socl1alertreporting","Write clear, actionable alert reports and escalations."),
  ("SOC Workbooks and Lookups","socworkbookslookups","Use workbooks and lookups to speed up investigation."),
  ("SOC Metrics and Objectives","socmetricsobjectives","Measuring SOC performance: MTTD, MTTR and more."),
 ]),
 ("Foundations", "Core skills and context.", [
  ("Offensive Security Intro","offensivesecurityintrokKx12l39","How attackers think, to defend better."),
  ("Linux Fundamentals (Pt1)","linuxfundamentalspt15vm","Essential Linux commands in a live terminal."),
  ("Humans as Attack Vectors","humansattackvectors","Social engineering and the human side of attacks."),
  ("Systems as Attack Vectors","systemsattackvectors","How system weaknesses get exploited."),
  ("Careers in Cyber","careersincybersnwtz","Roles and paths across the cyber industry."),
 ]),
]
total = sum(len(c[2]) for c in cats)
assert total == 35, total

# ---------- tryhackme/README.md ----------
md = ["# TryHackMe Progress\n",
 f"Public profile: **[{THM.split('//')[1]}]({THM})**\n",
 f"**{total} rooms completed** (as of December 2026), currently working through the **SOC Level 1** path.\n",
 "Tools used: Splunk, Elastic/Kibana, Wireshark, PhishTool, URLScan.io, Dirbuster, Linux and Windows command line.\n"]
for name, blurb, rooms in cats:
    md.append(f"\n## {name}\n\n{blurb}\n\n| Room | What it covers |\n|---|---|")
    for t, slug, d in rooms:
        md.append(f"| [{t}]({R}{slug}) | {d} |")
open("tryhackme/README.md","w").write("\n".join(md)+"\n")

# ---------- README.md ----------
rd = f"""# Sayed Mirwais Agha — SOC Analyst Portfolio

Aspiring SOC / security analyst in Kitchener–Waterloo, Ontario. I bring 4+ years of hands-on industrial troubleshooting and equipment-maintenance experience to security work: methodical diagnosis, careful logs, and calm under pressure.

**Live page:** https://{GH}.github.io/soc-analyst-portfolio/ · **TryHackMe:** [{GH}]({THM}) · **Email:** {EMAIL}

## Certifications
- Google Cybersecurity Certificate (2024)
- Google IT Support Professional Certificate (2023)

## Hands-on training — TryHackMe
**{total} rooms completed** (as of Dec 2026) and working through the **SOC Level 1** path.

| Area | Rooms |
|---|---|
""" + "\n".join(f"| {n} | {len(r)} |" for n,_,r in cats) + f"""

Full list with links: [tryhackme/README.md](tryhackme/README.md)

## Projects
- **[AI Review Reply](https://github.com/{GH}/ai-review-reply)** — Node.js/Express tool that drafts replies to Google reviews with the Claude API. I built it for local businesses and run it as a live service.

## Skills
Splunk (SPL) · Elastic/Kibana · Wireshark · phishing analysis (PhishTool, URLScan.io) · MITRE ATT&CK · Cyber Kill Chain · alert triage and reporting · Linux · Windows · Node.js

## Currently working on
- Finishing the TryHackMe SOC Level 1 path
- Building a Wazuh home SIEM lab and writing up real detections (planned, not yet published)
"""
open("README.md","w").write(rd)

# ---------- docs/index.html ----------
def card(t, slug, d):
    return f'<a class="room" href="{R}{slug}" target="_blank" rel="noopener"><strong>{html.escape(t)}</strong><span>{html.escape(d)}</span></a>'
sections = "\n".join(
  f'<section><h2>{html.escape(n)} <small>{len(r)}</small></h2><p class="sub">{html.escape(b)}</p><div class="grid">'+"".join(card(*x) for x in r)+'</div></section>'
  for n,b,r in cats)
page = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sayed Agha — SOC Analyst Portfolio</title>
<meta name="description" content="SOC analyst portfolio: Google Cybersecurity Certificate, {total} TryHackMe rooms, Splunk, phishing analysis and network analysis.">
<style>
:root{{--canvas:#010102;--s1:#0f1011;--s2:#141516;--hair:#23252a;--hair2:#34343a;--ink:#f7f8f8;--muted:#d0d6e0;--subtle:#8a8f98;--accent:#5e6ad2;--accent-h:#828fff;--ok:#27a644}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--canvas);color:var(--ink);font:16px/1.55 -apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Roboto,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
.wrap{{max-width:1040px;margin:0 auto;padding:0 20px}}
nav{{display:flex;justify-content:space-between;align-items:center;padding:20px 0;border-bottom:1px solid var(--hair)}}
nav b{{letter-spacing:-.3px}}nav a{{color:var(--muted);text-decoration:none;margin-left:20px;font-size:14px}}nav a:hover{{color:var(--ink)}}
header.hero{{padding:72px 0 48px}}
h1{{font-size:clamp(34px,6vw,60px);line-height:1.08;letter-spacing:-.04em;margin:0 0 16px;font-weight:600}}
.lead{{color:var(--muted);font-size:19px;max-width:680px;margin:0 0 28px}}
.btn{{display:inline-block;padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:500;font-size:15px;margin:0 10px 10px 0;border:1px solid var(--hair2);color:var(--ink)}}
.btn.p{{background:var(--accent);border-color:var(--accent)}}.btn.p:hover{{background:var(--accent-h)}}.btn:hover{{border-color:var(--subtle)}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:8px 0 56px}}
.stat{{background:var(--s1);border:1px solid var(--hair);border-radius:12px;padding:18px}}
.stat b{{display:block;font-size:30px;letter-spacing:-.03em}}.stat span{{color:var(--subtle);font-size:13px}}
h2{{font-size:26px;letter-spacing:-.02em;margin:0 0 4px;font-weight:600}}h2 small{{color:var(--subtle);font-weight:400;font-size:15px;margin-left:6px}}
.sub{{color:var(--subtle);margin:0 0 16px}}section{{margin:0 0 44px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px}}
.room{{display:flex;flex-direction:column;gap:6px;background:var(--s1);border:1px solid var(--hair);border-radius:12px;padding:16px;text-decoration:none;color:var(--ink)}}
.room:hover{{border-color:var(--accent);background:var(--s2)}}.room span{{color:var(--subtle);font-size:14px}}
.chips{{display:flex;flex-wrap:wrap;gap:8px}}.chip{{border:1px solid var(--hair2);border-radius:999px;padding:5px 12px;font-size:14px;color:var(--muted)}}
.panel{{background:var(--s1);border:1px solid var(--hair);border-radius:12px;padding:20px;margin-bottom:12px}}
.panel h3{{margin:0 0 6px;font-size:18px}}.panel p{{margin:0;color:var(--muted)}}a{{color:var(--accent-h)}}
footer{{border-top:1px solid var(--hair);padding:28px 0 48px;color:var(--subtle);font-size:14px}}
:focus-visible{{outline:2px solid var(--accent-h);outline-offset:2px}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
</style></head><body><div class="wrap">
<nav><b>Sayed Agha</b><div><a href="#training">Training</a><a href="#projects">Projects</a><a href="#contact">Contact</a></div></nav>
<header class="hero">
<h1>SOC analyst in training.<br>Builder by trade.</h1>
<p class="lead">Kitchener–Waterloo, Ontario. Four years of industrial troubleshooting taught me to diagnose methodically and document everything. I now apply that to security operations: alert triage, log investigation and phishing analysis.</p>
<a class="btn p" href="{THM}" target="_blank" rel="noopener">TryHackMe profile</a>
<a class="btn" href="mailto:{EMAIL}">Email me</a>
<a class="btn" href="https://github.com/{GH}" target="_blank" rel="noopener">GitHub</a>
</header>
<div class="stats">
<div class="stat"><b>{total}</b><span>TryHackMe rooms completed</span></div>
<div class="stat"><b>Top 10%</b><span>TryHackMe ranking</span></div>
<div class="stat"><b>2</b><span>Google certificates (Cybersecurity, IT Support)</span></div>
<div class="stat"><b>SOC L1</b><span>learning path in progress</span></div>
</div>
<div id="training">{sections}</div>
<section><h2>Tools &amp; skills</h2><p class="sub">Used in the rooms above and in my own projects.</p><div class="chips">
{"".join(f'<span class="chip">{s}</span>' for s in ["Splunk (SPL)","Elastic / Kibana","Wireshark","PhishTool","URLScan.io","MITRE ATT&amp;CK","Cyber Kill Chain","Alert triage","Linux","Windows","Node.js","Claude API"])}
</div></section>
<section id="projects"><h2>Projects</h2><p class="sub">Real work, not just course material.</p>
<div class="panel"><h3><a href="https://github.com/{GH}/ai-review-reply">AI Review Reply</a></h3><p>Node.js/Express app that drafts replies to Google reviews using the Claude API. I built it for local businesses and run it as a live service. Secrets are kept in environment variables; the repo ships only a blank <code>.env.example</code>.</p></div>
<div class="panel"><h3>Wazuh home SIEM lab <small style="color:var(--subtle);font-weight:400">· planned</small></h3><p>Deploying Wazuh, enrolling my own devices and writing a custom detection rule, with write-ups of real alerts.</p></div>
</section>
<section><h2>Certifications</h2><div class="panel"><h3>Google Cybersecurity Certificate</h3><p>2024</p></div><div class="panel"><h3>Google IT Support Professional Certificate</h3><p>2023</p></div></section>
<footer id="contact">Contact: <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{THM}">TryHackMe</a> · <a href="https://github.com/{GH}">GitHub</a><br>Training counts as of December 2026.</footer>
</div></body></html>"""
open("docs/index.html","w").write(page)
print("built", total)
