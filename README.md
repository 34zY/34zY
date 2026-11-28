<p align="center">
  <img src="assets/header.svg" alt="Hamza Terir, offensive security" width="900">
</p>

<p align="center">
  <b>Offensive security engineer</b> · pentest · exploit development · reverse engineering
</p>

<p align="center">
  <img src="https://img.shields.io/badge/OSCP-certified-E5484D?style=for-the-badge" alt="OSCP">
  <img src="https://img.shields.io/badge/CRTP-certified-E5484D?style=for-the-badge" alt="CRTP">
  <img src="https://img.shields.io/badge/ANSSI-CSPN%20evaluator-1F1F23?style=for-the-badge" alt="ANSSI CSPN evaluator">
  <img src="https://img.shields.io/badge/Paris-FR-1F1F23?style=for-the-badge" alt="Paris, FR">
  <img src="https://img.shields.io/badge/status-available-2EA043?style=for-the-badge" alt="Available">
</p>

```console
$ whoami
Hamza Terir (34zY), offensive security engineer based in Paris

$ cat focus.txt
web & appsec · active directory · iot/ot/ics · embedded · medical devices · ai/llm · red team

$ cat approach.txt
every finding ships with a working proof of concept and a clear remediation path
```

## Attack surface

<p>
  <img src="https://img.shields.io/badge/Web%20%26%20AppSec-0E0E10?style=flat-square&logo=owasp&logoColor=E5484D" alt="Web and AppSec">
  <img src="https://img.shields.io/badge/Active%20Directory-0E0E10?style=flat-square&logo=windows&logoColor=E5484D" alt="Active Directory">
  <img src="https://img.shields.io/badge/IoT%2FOT%2FICS-0E0E10?style=flat-square&logo=raspberrypi&logoColor=E5484D" alt="IoT, OT, ICS">
  <img src="https://img.shields.io/badge/Embedded-0E0E10?style=flat-square&logo=arm&logoColor=E5484D" alt="Embedded">
  <img src="https://img.shields.io/badge/AI%20%2F%20LLM-0E0E10?style=flat-square&logo=huggingface&logoColor=E5484D" alt="AI and LLM">
  <img src="https://img.shields.io/badge/Reverse%20engineering-0E0E10?style=flat-square&logo=ghidra&logoColor=E5484D" alt="Reverse engineering">
</p>

## Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black" alt="C">
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white" alt="C++">
  <img src="https://img.shields.io/badge/Assembly-6E4C13?style=flat-square&logo=assemblyscript&logoColor=white" alt="Assembly">
  <img src="https://img.shields.io/badge/PowerShell-5391FE?style=flat-square&logo=powershell&logoColor=white" alt="PowerShell">
  <img src="https://img.shields.io/badge/PHP-777BB4?style=flat-square&logo=php&logoColor=white" alt="PHP">
  <img src="https://img.shields.io/badge/.NET-512BD4?style=flat-square&logo=dotnet&logoColor=white" alt=".NET">
</p>

## Selected engagements

Vulnerabilities found during client engagements. Client names, targets and exploit code are withheld.

| Target | Finding | Severity | Status |
|---|---|---|---|
| Web application | Path traversal and file inclusion, leading to data exposure | ![CVSS 9.8](https://img.shields.io/badge/CVSS-9.8-B60205?style=flat-square) | Reported, no vendor response |
| Web application | Stored XSS to session theft, plus CSRF | ![CVSS 9.3](https://img.shields.io/badge/CVSS-9.3-B60205?style=flat-square) | Reported, no vendor response |
| Web application | Reflected XSS to open redirect | ![CVSS 8.7](https://img.shields.io/badge/CVSS-8.7-D93F0B?style=flat-square) | Reported, no vendor response |
| Web application | HTTP TRACE (XST) with reflected XSS | ![CVSS 8.7](https://img.shields.io/badge/CVSS-8.7-D93F0B?style=flat-square) | Reported, no vendor response |
| Embedded device | Secure boot bypass to root command execution | ![CVSS 8.4](https://img.shields.io/badge/CVSS-8.4-D93F0B?style=flat-square) | Reported, status to confirm |

## Tools

| Project | What it does |
|---|---|
| [**Nerv0usR4bbit**](https://github.com/34zY/Nerv0usR4bbit) | Post-exploitation Windows enumeration |
| [**GitHarvest3r**](https://github.com/34zY/GitHarvest3r) | CVE and exploit gathering from GitHub |
| [**Process-Injection-Samples**](https://github.com/34zY/Process-Injection-Samples) | Process injection study samples in C (educational) |
| [**Windows-LPE-CheatSheet**](https://github.com/34zY/Windows-Local-Privilege-Escalation-CheatSheet) | Windows privilege escalation methodology |
| [**Kairos**](https://huggingface.co/34zY/Kairos) | Apache-2.0 0.3B decision model for semantic routing |

<details>
<summary><b>Ported and improved public PoCs</b></summary>

<br>

Public proof-of-concept code I ported or improved. The vulnerabilities belong to their original authors and vendors.

| Project | Subject |
|---|---|
| [CVE-2026-86950](https://github.com/34zY/CVE-2026-86950) | Apple CoreGraphics integer overflow, patched in iOS and macOS 26.7.1 |
| [CVE-2025-52970](https://github.com/34zY/CVE-2025-52970) | FortiWeb authentication bypass to RCE |
| [CVE-2025-14177](https://github.com/34zY/CVE-2025-14177) | PHP `getimagesize()` heap memory leak |
| [CVE-2017-6074-DOS](https://github.com/34zY/CVE-2017-6074-DOS) | Linux DCCP use-after-free, DoS demonstration |
| [CVE-2021-40444 PoC](https://github.com/34zY/Microsoft-Office-Word-MSHTML-Remote-Code-Execution-Exploit) | MSHTML remote code execution via Word |

</details>

## Contact

<p>
  <a href="https://34zy.red"><img src="https://img.shields.io/badge/Portfolio-34zy.red-E5484D?style=for-the-badge" alt="Portfolio"></a>
  <a href="https://huggingface.co/34zY"><img src="https://img.shields.io/badge/Hugging%20Face-34zY-FFCC33?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face"></a>
</p>
