<div align="center">

![34zY Profile](https://user-images.githubusercontent.com/55347142/211002477-ecc6fd73-4737-48fe-9318-c060da94899e.svg)

# Hamza TERIR — 34zY

**Vulnerability Researcher | Red Team Operator**

Full disclosure of 0-day vulnerabilities discovered during security assessments.

[![TryHackMe Badge](https://tryhackme-badges.s3.amazonaws.com/34zY.png)](https://tryhackme.com/p/34zY)

</div>

---

## 🔴 0-Day Vulnerabilities Discovered

<style>
  .vuln-list {
    margin: 20px 0;
  }
  .vuln-item {
    display: flex;
    align-items: center;
    padding: 12px 16px;
    margin: 8px 0;
    border-radius: 6px;
    border-left: 4px solid;
    gap: 12px;
  }
  .vuln-critical {
    background-color: rgba(139, 0, 0, 0.15);
    border-left-color: #8b0000;
  }
  .vuln-high {
    background-color: rgba(220, 20, 60, 0.15);
    border-left-color: #dc143c;
  }
  .vuln-medium {
    background-color: rgba(255, 200, 0, 0.15);
    border-left-color: #ffc800;
  }
  .vuln-badge {
    font-weight: bold;
    padding: 4px 8px;
    border-radius: 3px;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    min-width: 80px;
    text-align: center;
  }
  .badge-critical {
    background-color: #8b0000;
    color: white;
  }
  .badge-high {
    background-color: #dc143c;
    color: white;
  }
  .badge-medium {
    background-color: #ffc800;
    color: #222;
  }
  .vuln-name {
    font-weight: 600;
    flex: 1;
  }
  .vuln-target {
    font-size: 12px;
    color: #666;
    flex: 1;
  }
  .vuln-cvss {
    font-weight: bold;
    min-width: 60px;
    text-align: center;
  }
  .vuln-repo {
    text-decoration: none;
    color: #0066cc;
    font-weight: 500;
  }
  .vuln-repo:hover {
    text-decoration: underline;
  }
  .severity-section {
    margin: 30px 0;
  }
</style>

<div class="severity-section">

### <span style="color: #8b0000;">🔴 CRITICAL (CVSS ≥ 9.0)</span>

<div class="vuln-list">

<div class="vuln-item vuln-critical">
  <span class="vuln-badge badge-critical">CRITICAL</span>
  <div style="flex: 1;">
    <div class="vuln-name">Firebase Firestore BAC + ATO Chain</div>
    <div class="vuln-target">A2MICILE RNT (fr.atr.rnt v1.6.41)</div>
  </div>
  <div class="vuln-cvss" style="color: #8b0000;">10.0</div>
  <a href="https://github.com/34zY/0day-Exploit-code/tree/main/firebase-firestore-bac-ato" class="vuln-repo">→ View</a>
</div>

<div class="vuln-item vuln-critical">
  <span class="vuln-badge badge-critical">CRITICAL</span>
  <div style="flex: 1;">
    <div class="vuln-name">Pytheas Directory Traversal + RFI + SSRF DoS</div>
    <div class="vuln-target">Pytheas Platform</div>
  </div>
  <div class="vuln-cvss" style="color: #8b0000;">9.8</div>
  <a href="https://github.com/34zY/0day-Exploit-code/tree/main/pytheas-traversal-rfi-ssrf-dos" class="vuln-repo">→ View</a>
</div>

<div class="vuln-item vuln-critical">
  <span class="vuln-badge badge-critical">CRITICAL</span>
  <div style="flex: 1;">
    <div class="vuln-name">Phylum EDI Stored XSS</div>
    <div class="vuln-target">Phylum Platform</div>
  </div>
  <div class="vuln-cvss" style="color: #8b0000;">9.3</div>
  <a href="https://github.com/34zY/0day-Exploit-code/tree/main/phylumedi-stored-xss" class="vuln-repo">→ View</a>
</div>

</div>

</div>

<div class="severity-section">

### <span style="color: #dc143c;">🟥 HIGH (CVSS 7.0-8.9)</span>

<div class="vuln-list">

<div class="vuln-item vuln-high">
  <span class="vuln-badge badge-high">HIGH</span>
  <div style="flex: 1;">
    <div class="vuln-name">ARM Cortex-A53 U-Boot HAB Bypass → RCE</div>
    <div class="vuln-target">IOTG-IMX8 (AGREGIO EDF)</div>
  </div>
  <div class="vuln-cvss" style="color: #dc143c;">8.4</div>
  <a href="https://github.com/34zY/0day-Exploit-code/tree/main/arm-cortex-a53-uboot-rce" class="vuln-repo">→ View</a>
</div>

<div class="vuln-item vuln-high">
  <span class="vuln-badge badge-high">HIGH</span>
  <div style="flex: 1;">
    <div class="vuln-name">GRR XST + Reflected XSS → Open Redirect</div>
    <div class="vuln-target">GRR Platform</div>
  </div>
  <div class="vuln-cvss" style="color: #dc143c;">8.7</div>
  <a href="https://github.com/34zY/0day-Exploit-code/tree/main/grr-xst-csrf" class="vuln-repo">→ View</a>
</div>

<div class="vuln-item vuln-high">
  <span class="vuln-badge badge-high">HIGH</span>
  <div style="flex: 1;">
    <div class="vuln-name">SedithRH Reflected XSS → Open Redirect</div>
    <div class="vuln-target">SedithRH Platform</div>
  </div>
  <div class="vuln-cvss" style="color: #dc143c;">8.7</div>
  <a href="https://github.com/34zY/0day-Exploit-code/tree/main/seditrh-csrf-xss-openredirect" class="vuln-repo">→ View</a>
</div>

<div class="vuln-item vuln-high">
  <span class="vuln-badge badge-high">HIGH</span>
  <div style="flex: 1;">
    <div class="vuln-name">Dorksearch Reflected XSS</div>
    <div class="vuln-target">Dorksearch Platform</div>
  </div>
  <div class="vuln-cvss" style="color: #dc143c;">8.7</div>
  <a href="https://github.com/34zY/0day-Exploit-code/tree/main/dorksearch-reflected-xss" class="vuln-repo">→ View</a>
</div>

<div class="vuln-item vuln-high">
  <span class="vuln-badge badge-high">HIGH</span>
  <div style="flex: 1;">
    <div class="vuln-name">ElementsKit Lite ≤ 3.7.6 Missing Auth</div>
    <div class="vuln-target">WordPress Plugin</div>
  </div>
  <div class="vuln-cvss" style="color: #dc143c;">7.5</div>
  <a href="https://github.com/34zY/0day-Exploit-code/tree/main/elementskit-auth-bypass" class="vuln-repo">→ View</a>
</div>

</div>

</div>

<div class="severity-section">

### <span style="color: #ffc800;">🟨 MEDIUM (CVSS < 7.0)</span>

<div class="vuln-list">

<div class="vuln-item vuln-medium">
  <span class="vuln-badge badge-medium">MEDIUM</span>
  <div style="flex: 1;">
    <div class="vuln-name">XML Entity Expansion DoS (Billion Laughs)</div>
    <div class="vuln-target">Generic XML/JSON parsers</div>
  </div>
  <div class="vuln-cvss" style="color: #ffc800;">6.5</div>
  <a href="https://github.com/34zY/0day-Exploit-code/tree/main/xml-entity-expansion-dos" class="vuln-repo">→ View</a>
</div>

<div class="vuln-item vuln-medium">
  <span class="vuln-badge badge-medium">MEDIUM</span>
  <div style="flex: 1;">
    <div class="vuln-name">KOELIS Kiosk Utilman Backdoor + UWF Persistence</div>
    <div class="vuln-target">Windows Embedded/IoT</div>
  </div>
  <div class="vuln-cvss" style="color: #ffc800;">Post-admin</div>
  <a href="https://github.com/34zY/0day-Exploit-code/tree/main/koelis-kiosk-utilman-backdoor" class="vuln-repo">→ View</a>
</div>

</div>

</div>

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
