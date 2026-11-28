<p align="center">
  <img src="assets/header.svg" alt="Hamza Terir, offensive security" width="900">
</p>

## About

Offensive security engineer. Penetration testing across web and AppSec, Active Directory, IoT/OT/ICS and embedded, medical devices, AI/LLM systems, and red team operations. I write exploits for public vulnerabilities and build tools for recon and post-exploitation.

- Certifications: OSCP, CRTP
- Evaluator: ANSSI CSPN
- Based in Paris, France

## Tools

| Project | What it does |
|---|---|
| [Nerv0usR4bbit](https://github.com/34zY/Nerv0usR4bbit) | Post-exploitation Windows enumeration |
| [GitHarvest3r](https://github.com/34zY/GitHarvest3r) | CVE and exploit gathering from GitHub |
| [Process-Injection-Samples](https://github.com/34zY/Process-Injection-Samples) | Process injection study samples in C (educational) |
| [Windows-Local-Privilege-Escalation-CheatSheet](https://github.com/34zY/Windows-Local-Privilege-Escalation-CheatSheet) | Windows privilege escalation methodology |
| [Kairos](https://huggingface.co/34zY/Kairos) | Apache-2.0 0.3B decision model for semantic routing |

## Ported and improved public PoCs

Public proof-of-concept code I ported or improved. The vulnerabilities belong to their original authors and vendors.

| Project | Subject |
|---|---|
| [CVE-2026-86950](https://github.com/34zY/CVE-2026-86950) | Apple CoreGraphics integer overflow, patched in iOS and macOS 26.7.1 |
| [CVE-2025-52970](https://github.com/34zY/CVE-2025-52970) | FortiWeb authentication bypass to RCE |
| [CVE-2025-14177](https://github.com/34zY/CVE-2025-14177) | PHP `getimagesize()` heap memory leak |
| [CVE-2017-6074-DOS](https://github.com/34zY/CVE-2017-6074-DOS) | Linux DCCP use-after-free, DoS demonstration |
| [CVE-2021-40444 PoC](https://github.com/34zY/Microsoft-Office-Word-MSHTML-Remote-Code-Execution-Exploit) | MSHTML remote code execution via Word (CVE-2021-40444) |

## Selected engagements

Anonymized summaries of vulnerabilities found during client engagements. Client names, targets and exploit code are withheld.

| Sector | Target type | Finding | CVSS | Status |
|---|---|---|---|---|
| SaaS | Web platform | Reflected XSS to open redirect | 8.7 | Reported, no vendor response |
| B2B | Document platform | Stored XSS to session theft, plus CSRF | 9.3 | Reported, no vendor response |
| Public sector | Web portal | Path traversal and file inclusion, leading to data exposure | 9.8 | Reported, no vendor response |
| Web | Web application | HTTP TRACE (XST) with reflected XSS | 8.7 | Reported, no vendor response |
| Industrial | Embedded device | Secure boot bypass to root command execution | 8.4 | Reported, status to confirm |

## Writeups and portfolio

Full writeups and the portfolio are at [34zy.red](https://34zy.red).

## Contact

[![Portfolio](https://img.shields.io/badge/Portfolio-34zy.red-E5484D?style=flat-square)](https://34zy.red)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-34zY-FFCC33?style=flat-square&logo=huggingface&logoColor=black)](https://huggingface.co/34zY)
