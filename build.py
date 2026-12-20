#!/usr/bin/env python3
"""Builds the public pages from the Meter repo's text (ios/appstore/privacy.md and support.md).
The contact link is CONTACT below; no e-mail address is ever printed (the build stops if one is found)."""
import html, pathlib, re, sys
HERE = pathlib.Path(__file__).parent
SRC = pathlib.Path.home() / "AppDevelopment/Meter/ios/appstore"
CONTACT = (HERE / "contact-url.txt").read_text().strip() if (HERE / "contact-url.txt").exists() else ""
CSS = ":root{color-scheme:light dark}body{overflow-wrap:break-word;font:17px/1.55 -apple-system,system-ui,sans-serif;max-width:680px;margin:0 auto;padding:32px 20px 64px;color:#1c1c1e;background:#fff}h1{font-size:30px;line-height:1.2;margin:0 0 8px}h2{font-size:20px;margin:32px 0 8px}a{color:#0a66c2}ul,ol{padding-left:22px}li{margin:6px 0}footer{margin-top:48px;font-size:15px;color:#6b6b70}@media(prefers-color-scheme:dark){body{color:#eee;background:#111}a{color:#6ab0ff}footer{color:#9a9aa0}}"
def inline(t):
    t = html.escape(t, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
def md(text):
    out, lst = [], None
    for line in text.split("\n"):
        m = re.match(r"(- |\d+\. )(.*)", line); kind = None if not m else ("ul" if m[1] == "- " else "ol")
        if lst and kind != lst: out.append(f"</{lst}>"); lst = None
        if m:
            if not lst: out.append(f"<{kind}>"); lst = kind
            out.append(f"<li>{inline(m[2])}</li>")
        elif line.startswith("## "): out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("# "): out.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.strip(): out.append(f"<p>{inline(line)}</p>")
    if lst: out.append(f"</{lst}>")
    return "\n".join(out)
def page(title, body): return f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{html.escape(title)}</title>\n<style>{CSS}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n'
contact = f'<p><a href="{CONTACT}">Write a message on GitHub</a>. It needs a free GitHub account, and what you write there is public, so leave out anything private.</p>' if CONTACT else "<p>CONTACT NOT SET</p>"
privacy = (SRC / "privacy.md").read_text(); support = (SRC / "support.md").read_text()
privacy = re.sub(r"\n## Contact\n.*", "\n", privacy, flags=re.S)
privacy = privacy.replace("ask at the address below and you will get", "ask there and you will get")
privacy = privacy.replace("If you write for support, your message and anything you attach are used only to answer you.", "If you write for support, your message is used only to answer you. It is posted on GitHub, where anyone can read it with your GitHub name, under GitHub's privacy policy.")
support, n = re.subn(r"\nContact: \S+@\S+\n", "\n", support); assert n == 1, "the source text changed: check the contact line"
support = support.split("\n## Privacy")[0]
ASK = "Please say which device and iOS or iPadOS version you have, and what input you were measuring."
assert ASK in support; support = support.replace(ASK + "\n", "")
privacy = privacy.replace("You can ask for them to be deleted.", "You can ask for it to be deleted.")
assert "It is posted on GitHub" in privacy and "ask there and you" in privacy
nav = '<footer><a href="support.html">Support</a> &nbsp; <a href="privacy.html">Privacy</a></footer>'
# Remote for Onkyo (Mac), from the OnkyoRemote repo's appstore/ text.
RSRC = pathlib.Path.home() / "AppDevelopment/OnkyoRemote/appstore"
r_privacy = (RSRC / "privacy.md").read_text().rstrip() + "\n- If you write for support, your message is posted on GitHub, where anyone can read it with your GitHub name, under GitHub's privacy policy.\n"
r_support = (RSRC / "support.md").read_text()
R_ASK = "Please say which receiver model and which macOS version you have."
pages_r = {
 "remote-for-onkyo/privacy.html": page("Remote for Onkyo: Privacy", md(r_privacy) + "\n<h2>Contact</h2>\n" + contact + nav),
 "remote-for-onkyo/support.html": page("Remote for Onkyo: Support", md(r_support) + "\n<h2>Contact</h2>\n" + contact + f"\n<p>{R_ASK}</p>" + '\n<h2>Privacy</h2>\n<p><a href="privacy.html">Remote for Onkyo: Privacy</a></p>' + nav),
}
(HERE / "remote-for-onkyo").mkdir(exist_ok=True)
# ZenTime (iPhone), from the blocker repo's appstore/ text.
ZSRC = pathlib.Path.home() / "AppDevelopment/blocker/appstore"
z_privacy = (ZSRC / "privacy.md").read_text().rstrip() + "\n- If you write for support, your message is posted on GitHub, where anyone can read it with your GitHub name, under GitHub's privacy policy.\n"
z_support = (ZSRC / "support.md").read_text()
Z_ASK = "Please say which iPhone and which iOS version you have."
pages_z = {
 "zentime/privacy.html": page("ZenTime: Privacy", md(z_privacy) + "\n<h2>Contact</h2>\n" + contact + nav),
 "zentime/support.html": page("ZenTime: Support", md(z_support) + "\n<h2>Contact</h2>\n" + contact + f"\n<p>{Z_ASK}</p>" + '\n<h2>Privacy</h2>\n<p><a href="privacy.html">ZenTime: Privacy</a></p>' + nav),
}
(HERE / "zentime").mkdir(exist_ok=True)
# Lakeridge Lights (iPhone + iPad), from the house-lights repo's appstore/ text.
LSRC = pathlib.Path.home() / "AppDevelopment/house-lights/appstore"
l_privacy = (LSRC / "privacy.md").read_text().rstrip() + "\n- If you write for support, your message is posted on GitHub, where anyone can read it with your GitHub name, under GitHub's privacy policy.\n"
l_support = (LSRC / "support.md").read_text()
L_ASK = "Please say which iPhone or iPad, which iOS version and which light models you have."
pages_l = {
 "lakeridge-lights/privacy.html": page("Lakeridge Lights: Privacy", md(l_privacy) + "\n<h2>Contact</h2>\n" + contact + nav),
 "lakeridge-lights/support.html": page("Lakeridge Lights: Support", md(l_support) + "\n<h2>Contact</h2>\n" + contact + f"\n<p>{L_ASK}</p>" + '\n<h2>Privacy</h2>\n<p><a href="privacy.html">Lakeridge Lights: Privacy</a></p>' + nav),
}
(HERE / "lakeridge-lights").mkdir(exist_ok=True)
# PracticeLog (iPhone), from the practicelog repo's appstore/ text.
PSRC = pathlib.Path.home() / "AppDevelopment/practicelog/appstore"
p_privacy = (PSRC / "privacy.md").read_text().rstrip() + "\n- If you write for support, your message is posted on GitHub, where anyone can read it with your GitHub name, under GitHub's privacy policy.\n"
p_support = (PSRC / "support.md").read_text()
P_ASK = "Please say which iPhone, which iOS version and which instrument you play."
pages_p = {
 "practicelog/privacy.html": page("PracticeLog: Privacy", md(p_privacy) + "\n<h2>Contact</h2>\n" + contact + nav),
 "practicelog/support.html": page("PracticeLog: Support", md(p_support) + "\n<h2>Contact</h2>\n" + contact + f"\n<p>{P_ASK}</p>" + '\n<h2>Privacy</h2>\n<p><a href="privacy.html">PracticeLog: Privacy</a></p>' + nav),
}
(HERE / "practicelog").mkdir(exist_ok=True)
# VoiceFix (iPhone), from the voicefix repo's appstore/ text.
VSRC = pathlib.Path.home() / "AppDevelopment/voicefix/appstore"
v_privacy = (VSRC / "privacy.md").read_text().rstrip() + "\n- If you write for support, your message is posted on GitHub, where anyone can read it with your GitHub name, under GitHub's privacy policy.\n"
v_support = (VSRC / "support.md").read_text()
V_PAGE = '<p><a href="./">Hear what VoiceFix does: before and after examples</a></p>'
V_ASK = "Please say which iPhone and which iOS version you have, and what kind of file you opened."
pages_v = {
 "voicefix/privacy.html": page("VoiceFix: Privacy", md(v_privacy) + "\n<h2>Contact</h2>\n" + contact + nav),
 "voicefix/support.html": page("VoiceFix: Support", md(v_support).replace("</h1>", "</h1>\n" + V_PAGE, 1) + "\n<h2>Contact</h2>\n" + contact + f"\n<p>{V_ASK}</p>" + '\n<h2>Privacy</h2>\n<p><a href="privacy.html">VoiceFix: Privacy</a></p>' + nav),
}
(HERE / "voicefix").mkdir(exist_ok=True)
# WindDown (iPhone), from the winddown repo's appstore/ text.
WSRC = pathlib.Path.home() / "AppDevelopment/winddown/appstore"
w_privacy = (WSRC / "privacy.md").read_text().rstrip() + "\n- If you write for support, your message is posted on GitHub, where anyone can read it with your GitHub name, under GitHub's privacy policy.\n"
w_support = (WSRC / "support.md").read_text()
W_ASK = "Please say which iPhone and which iOS version you have."
pages_w = {
 "winddown/privacy.html": page("WindDown: Privacy", md(w_privacy) + "\n<h2>Contact</h2>\n" + contact + nav),
 "winddown/support.html": page("WindDown: Support", md(w_support) + "\n<h2>Contact</h2>\n" + contact + f"\n<p>{W_ASK}</p>" + '\n<h2>Privacy</h2>\n<p><a href="privacy.html">WindDown: Privacy</a></p>' + nav),
}
(HERE / "winddown").mkdir(exist_ok=True)
# Cry Alert: Baby Monitor (iPhone), from the babymonitor repo's appstore/ text.
BSRC = pathlib.Path.home() / "AppDevelopment/babymonitor/appstore"
b_privacy = (BSRC / "privacy.md").read_text().rstrip() + "\n- If you write for support, your message is posted on GitHub, where anyone can read it with your GitHub name, under GitHub's privacy policy.\n"
b_support = (BSRC / "support.md").read_text()
B_ASK = "Please say which two iPhones and which iOS versions you have."
pages_b = {
 "babymonitor/privacy.html": page("Cry Alert: Privacy", md(b_privacy) + "\n<h2>Contact</h2>\n" + contact + nav),
 "babymonitor/support.html": page("Cry Alert: Support", md(b_support) + "\n<h2>Contact</h2>\n" + contact + f"\n<p>{B_ASK}</p>" + '\n<h2>Privacy</h2>\n<p><a href="privacy.html">Cry Alert: Privacy</a></p>' + nav),
}
(HERE / "babymonitor").mkdir(exist_ok=True)
# ReadAloud (iPhone), from the readaloud repo's appstore/ text.
RASRC = pathlib.Path.home() / "AppDevelopment/readaloud/appstore"
ra_privacy = (RASRC / "privacy.md").read_text().rstrip() + "\n- If you write for support, your message is posted on GitHub, where anyone can read it with your GitHub name, under GitHub's privacy policy.\n"
ra_support = (RASRC / "support.md").read_text()
RA_ASK = "Please say which iPhone and which iOS version you have, and the web address if a page didn't come out right."
pages_ra = {
 "readaloud/privacy.html": page("ReadAloud: Privacy", md(ra_privacy) + "\n<h2>Contact</h2>\n" + contact + nav),
 "readaloud/support.html": page("ReadAloud: Support", md(ra_support) + "\n<h2>Contact</h2>\n" + contact + f"\n<p>{RA_ASK}</p>" + '\n<h2>Privacy</h2>\n<p><a href="privacy.html">ReadAloud: Privacy</a></p>' + nav),
}
(HERE / "readaloud").mkdir(exist_ok=True)
# Hum (iPhone), from the tinnitus repo's appstore/ text.
HSRC = pathlib.Path.home() / "AppDevelopment/tinnitus/appstore"
h_privacy = (HSRC / "privacy.md").read_text().rstrip() + "\n- If you write for support, your message is posted on GitHub, where anyone can read it with your GitHub name, under GitHub's privacy policy.\n"
h_support = (HSRC / "support.md").read_text()
H_ASK = "Please say which iPhone and which iOS version you have, and which headphones you use."
pages_h = {
 "tinnitus/privacy.html": page("Hum: Privacy", md(h_privacy) + "\n<h2>Contact</h2>\n" + contact + nav),
 "tinnitus/support.html": page("Hum: Support", md(h_support) + "\n<h2>Contact</h2>\n" + contact + f"\n<p>{H_ASK}</p>" + '\n<h2>Privacy</h2>\n<p><a href="privacy.html">Hum: Privacy</a></p>' + nav),
}
(HERE / "tinnitus").mkdir(exist_ok=True)
pages = {**pages_h, **pages_ra, **pages_b, **pages_w, **pages_v, **pages_p, **pages_r, **pages_z, **pages_l,
 "meter-remote/privacy.html": page("Meter Remote: Privacy", md(privacy) + "\n<h2>Contact</h2>\n" + contact + nav),
 "meter-remote/support.html": page("Meter Remote: Support", md(support) + "\n<h2>Contact</h2>\n" + contact + f"\n<p>{ASK}</p>" + '\n<h2>Privacy</h2>\n<p><a href="privacy.html">Meter Remote: Privacy</a></p>' + nav),
 "index.html": page("Apps", '<h1>Apps</h1>\n<h2>Meter Remote for iPhone and iPad</h2>\n<p><a href="meter-remote/support.html">Support</a> &nbsp; <a href="meter-remote/privacy.html">Privacy</a></p>\n<h2>Remote for Onkyo for Mac</h2>\n<p><a href="remote-for-onkyo/support.html">Support</a> &nbsp; <a href="remote-for-onkyo/privacy.html">Privacy</a></p>\n<h2>ZenTime for iPhone</h2>\n<p><a href="zentime/support.html">Support</a> &nbsp; <a href="zentime/privacy.html">Privacy</a></p>\n<h2>Lakeridge Lights for iPhone and iPad</h2>\n<p><a href="lakeridge-lights/support.html">Support</a> &nbsp; <a href="lakeridge-lights/privacy.html">Privacy</a></p>\n<h2>PracticeLog for iPhone</h2>\n<p><a href="practicelog/support.html">Support</a> &nbsp; <a href="practicelog/privacy.html">Privacy</a></p>\n<h2>VoiceFix for iPhone</h2>\n<p><a href="voicefix/">About</a> &nbsp; <a href="voicefix/support.html">Support</a> &nbsp; <a href="voicefix/privacy.html">Privacy</a></p>\n<h2>WindDown for iPhone</h2>\n<p><a href="winddown/support.html">Support</a> &nbsp; <a href="winddown/privacy.html">Privacy</a></p>\n<h2>Cry Alert: Baby Monitor for iPhone</h2>\n<p><a href="babymonitor/support.html">Support</a> &nbsp; <a href="babymonitor/privacy.html">Privacy</a></p>\n<h2>ReadAloud for iPhone</h2>\n<p><a href="readaloud/support.html">Support</a> &nbsp; <a href="readaloud/privacy.html">Privacy</a></p>\n<h2>Hum for iPhone</h2>\n<p><a href="tinnitus/support.html">Support</a> &nbsp; <a href="tinnitus/privacy.html">Privacy</a></p>'),
}
for p, t in pages.items():
    if re.search(r"[\w.+-]+@[\w-]+\.\w+", t): sys.exit(f"{p}: an e-mail address is in the page")
    (HERE / p).write_text(t); print(p, len(t))
if not CONTACT: print("CONTACT NOT SET: do not publish")
