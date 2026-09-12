<div align="center">

![34zY Profile](https://user-images.githubusercontent.com/55347142/211002477-ecc6fd73-4737-48fe-9318-c060da94899e.svg)

# Hamza TERIR — 34zY

**Vulnerability Researcher | Red Team Operator**

Full disclosure of 0-day vulnerabilities discovered during security assessments.

[![TryHackMe Badge](https://tryhackme-badges.s3.amazonaws.com/34zY.png)](https://tryhackme.com/p/34zY)

</div>

---

## 🔴 0-Day Vulnerabilities Discovered

### Critical (CVSS ≥ 9.0)

| Vulnerability | Target | CVSS | Repo |
|---|---|---|---|
| Firebase Firestore BAC + ATO Chain | A2MICILE RNT (fr.atr.rnt v1.6.41) | **10.0** | [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code/tree/main/firebase-firestore-bac-ato) |
| Pytheas Directory Traversal + RFI + SSRF DoS | Pytheas Platform | **9.8** | [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code/tree/main/pytheas-traversal-rfi-ssrf-dos) |
| Phylum EDI Stored XSS | Phylum Platform | **9.3** | [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code/tree/main/phylumedi-stored-xss) |

### High (CVSS 7.0-8.9)

| Vulnerability | Target | CVSS | Repo |
|---|---|---|---|
| ARM Cortex-A53 U-Boot HAB Bypass → RCE | IOTG-IMX8 (AGREGIO EDF) | **8.4** | [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code/tree/main/arm-cortex-a53-uboot-rce) |
| GRR XST + Reflected XSS → Open Redirect | GRR Platform | **8.7** | [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code/tree/main/grr-xst-csrf) |
| SedithRH Reflected XSS → Open Redirect | SedithRH Platform | **8.7** | [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code/tree/main/seditrh-csrf-xss-openredirect) |
| Dorksearch Reflected XSS | Dorksearch Platform | **8.7** | [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code/tree/main/dorksearch-reflected-xss) |
| ElementsKit Lite ≤ 3.7.6 Missing Auth | WordPress Plugin | **7.5** | [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code/tree/main/elementskit-auth-bypass) |

### Medium (CVSS < 7.0)

| Vulnerability | Target | CVSS | Repo |
|---|---|---|---|
| XML Entity Expansion DoS (Billion Laughs) | Generic XML/JSON parsers | **6.5** | [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code/tree/main/xml-entity-expansion-dos) |
| KOELIS Kiosk Utilman Backdoor + UWF Persistence | Windows Embedded/IoT | Post-admin | [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code/tree/main/koelis-kiosk-utilman-backdoor) |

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

## ⚖️ Disclosure

All vulnerabilities in this repository were discovered during authorized security assessments. Exploits are provided for educational and authorized security testing only.

Unauthorized access to computer systems is illegal.

---

<div align="center">

**Security through offense. Knowledge through research.**

Last Updated: 2026-09-12  |  [0day-Exploit-code](https://github.com/34zY/0day-Exploit-code)

</div>
