<div align="center">

![34zY Profile](https://user-images.githubusercontent.com/55347142/211002477-ecc6fd73-4737-48fe-9318-c060da94899e.svg)

# Hamza TERIR — 34zY

**Vulnerability Researcher | Red Team Operator**

Full disclosure of 0-day vulnerabilities discovered during security assessments.

[![TryHackMe Badge](https://tryhackme-badges.s3.amazonaws.com/34zY.png)](https://tryhackme.com/p/34zY)

</div>

---

## 🔴 0-Day Vulnerabilities Discovered

### 🔴 CRITICAL (CVSS ≥ 9.0)

<table>
<tr><th align="left" bgcolor="#f8d7da">Vulnerability</th><th align="left" bgcolor="#f8d7da">Target</th><th align="center" bgcolor="#f8d7da">CVSS</th><th bgcolor="#f8d7da"></th></tr>
<tr><td bgcolor="#fbe9eb"><strong>Firebase Firestore BAC + ATO Chain</strong></td><td bgcolor="#fbe9eb">A2MICILE RNT (fr.atr.rnt v1.6.41)</td><td align="center" bgcolor="#f8d7da"><strong>10.0</strong></td><td bgcolor="#fbe9eb"><a href="https://github.com/34zY/0day-Exploit-code/tree/main/firebase-firestore-bac-ato">→ View</a></td></tr>
<tr><td bgcolor="#fbe9eb"><strong>Pytheas Directory Traversal + RFI + SSRF DoS</strong></td><td bgcolor="#fbe9eb">Pytheas Platform</td><td align="center" bgcolor="#f8d7da"><strong>9.8</strong></td><td bgcolor="#fbe9eb"><a href="https://github.com/34zY/0day-Exploit-code/tree/main/pytheas-traversal-rfi-ssrf-dos">→ View</a></td></tr>
<tr><td bgcolor="#fbe9eb"><strong>Phylum EDI Stored XSS</strong></td><td bgcolor="#fbe9eb">Phylum Platform</td><td align="center" bgcolor="#f8d7da"><strong>9.3</strong></td><td bgcolor="#fbe9eb"><a href="https://github.com/34zY/0day-Exploit-code/tree/main/phylumedi-stored-xss">→ View</a></td></tr>
</table>

### 🟥 HIGH (CVSS 7.0-8.9)

<table>
<tr><th align="left" bgcolor="#ffe1e5">Vulnerability</th><th align="left" bgcolor="#ffe1e5">Target</th><th align="center" bgcolor="#ffe1e5">CVSS</th><th bgcolor="#ffe1e5"></th></tr>
<tr><td bgcolor="#fff2f4"><strong>ARM Cortex-A53 U-Boot HAB Bypass → RCE</strong></td><td bgcolor="#fff2f4">IOTG-IMX8 (AGREGIO EDF)</td><td align="center" bgcolor="#ffe1e5"><strong>8.4</strong></td><td bgcolor="#fff2f4"><a href="https://github.com/34zY/0day-Exploit-code/tree/main/arm-cortex-a53-uboot-rce">→ View</a></td></tr>
<tr><td bgcolor="#fff2f4"><strong>GRR XST + Reflected XSS → Open Redirect</strong></td><td bgcolor="#fff2f4">GRR Platform</td><td align="center" bgcolor="#ffe1e5"><strong>8.7</strong></td><td bgcolor="#fff2f4"><a href="https://github.com/34zY/0day-Exploit-code/tree/main/grr-xst-csrf">→ View</a></td></tr>
<tr><td bgcolor="#fff2f4"><strong>SedithRH Reflected XSS → Open Redirect</strong></td><td bgcolor="#fff2f4">SedithRH Platform</td><td align="center" bgcolor="#ffe1e5"><strong>8.7</strong></td><td bgcolor="#fff2f4"><a href="https://github.com/34zY/0day-Exploit-code/tree/main/seditrh-csrf-xss-openredirect">→ View</a></td></tr>
<tr><td bgcolor="#fff2f4"><strong>Dorksearch Reflected XSS</strong></td><td bgcolor="#fff2f4">Dorksearch Platform</td><td align="center" bgcolor="#ffe1e5"><strong>8.7</strong></td><td bgcolor="#fff2f4"><a href="https://github.com/34zY/0day-Exploit-code/tree/main/dorksearch-reflected-xss">→ View</a></td></tr>
<tr><td bgcolor="#fff2f4"><strong>ElementsKit Lite ≤ 3.7.6 Missing Auth</strong></td><td bgcolor="#fff2f4">WordPress Plugin</td><td align="center" bgcolor="#ffe1e5"><strong>7.5</strong></td><td bgcolor="#fff2f4"><a href="https://github.com/34zY/0day-Exploit-code/tree/main/elementskit-auth-bypass">→ View</a></td></tr>
</table>

### 🟨 MEDIUM (CVSS &lt; 7.0)

<table>
<tr><th align="left" bgcolor="#fff3cd">Vulnerability</th><th align="left" bgcolor="#fff3cd">Target</th><th align="center" bgcolor="#fff3cd">CVSS</th><th bgcolor="#fff3cd"></th></tr>
<tr><td bgcolor="#fffbef"><strong>XML Entity Expansion DoS (Billion Laughs)</strong></td><td bgcolor="#fffbef">Generic XML/JSON parsers</td><td align="center" bgcolor="#fff3cd"><strong>6.5</strong></td><td bgcolor="#fffbef"><a href="https://github.com/34zY/0day-Exploit-code/tree/main/xml-entity-expansion-dos">→ View</a></td></tr>
<tr><td bgcolor="#fffbef"><strong>KOELIS Kiosk Utilman Backdoor + UWF Persistence</strong></td><td bgcolor="#fffbef">Windows Embedded/IoT</td><td align="center" bgcolor="#fff3cd"><strong>Post-admin</strong></td><td bgcolor="#fffbef"><a href="https://github.com/34zY/0day-Exploit-code/tree/main/koelis-kiosk-utilman-backdoor">→ View</a></td></tr>
</table>

---

## 📊 Summary

- **Total Findings**: 12 vulnerabilities
- **Categories**: 7 hardware/firmware + 5 web vulnerabilities
- **CVSS Range**: 6.5 (Medium) → 10.0 (Critical)
- **Status**: Full disclosure with detailed writeups & exploits

---

## 📦 Main Repository

### [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code)

Organized folder-per-vulnerability structure:
- **cxsecurity.md** — Structured vulnerability record (CVE/CWE/CVSS/impact)
- **writeup.md** — Technical deep-dive with attack chains & ASCII diagrams
- **exploit.py / exploit.ps1** — Working proof-of-concept code

---

## ⚖️ Disclaimer

All vulnerabilities in this repository were discovered during authorized security assessments. Exploits are provided for educational and authorized security testing only.

Unauthorized access to computer systems is illegal.

---

<div align="center">

**Security through offense. Knowledge through research.**

Last Updated: 2026-09-12  |  [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code)

</div>
