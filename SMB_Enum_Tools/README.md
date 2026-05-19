# Kierrr Sec - SMB Enumeration Framework

> Custom Offensive SMB Reconnaissance Framework for Red Teaming & SMB Enumeration

![Python](https://img.shields.io/badge/Python-3.x-red)
![Platform](https://img.shields.io/badge/Platform-Linux-black)
![SMB](https://img.shields.io/badge/Protocol-SMB-darkred)
![Status](https://img.shields.io/badge/Status-Active-red)
![License](https://img.shields.io/badge/License-Educational-darkred)

---

# 🩸 Kierrr Sec

```bash
██╗  ██╗██╗███████╗██████╗ ██████╗ ██████╗     ███████╗███████╗ ██████╗
██║ ██╔╝██║██╔════╝██╔══██╗██╔══██╗██╔══██╗    ██╔════╝██╔════╝██╔════╝
█████╔╝ ██║█████╗  ██████╔╝██████╔╝██████╔╝    ███████╗█████╗  ██║
██╔═██╗ ██║██╔══╝  ██╔══██╗██╔══██╗██╔══██╗    ╚════██║██╔══╝  ██║
██║  ██╗██║███████╗██║  ██║██║  ██║██║  ██║    ███████║███████╗╚██████╗
╚═╝  ╚═╝╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝    ╚══════╝╚══════╝ ╚═════╝

              >>> SMB ENUMERATION FRAMEWORK <<<

        Crafted & Engineered by Kartiko (Kierrr)
```

---

# 🔥 Overview

**Kierrr Sec SMB Enumeration Framework** is a custom offensive SMB reconnaissance toolkit designed to automate enumeration against Windows and Samba environments.

This framework combines multiple `rpcclient` and `smbclient` enumeration techniques into a single interactive offensive utility.

Designed for:

- Hack The Box
- OSCP Practice Labs
- Red Team Reconnaissance
- SMB Enumeration
- Internal Pentesting
- Samba/Windows Analysis
- Null Session Discovery

---

# ⚡ Features

## ✅ RID User Enumeration
Enumerate usernames and RID values using RPC enumeration.

## ✅ Server Information Gathering
Identify:

- Server Name
- OS Version
- Platform ID
- Server Type

## ✅ Domain Enumeration
Enumerate:

- Domain Names
- Domain Information
- Domain Server Roles

## ✅ SMB Share Enumeration
Discover:

- SMB Shares
- Share Paths
- Share Descriptions

## ✅ Share Permission Analysis
Identify accessible shares and enumerate contents.

## ✅ Domain User Enumeration
Enumerate domain users via:

```bash
enumdomusers
```

## ✅ Deep User Query
Query detailed information using:

```bash
queryuser <RID>
```

## ✅ Full Auto Recon
Automatically execute all enumeration modules.

---

# 📂 Repository

## GitHub Repository

```bash
https://github.com/tikodjati/Pentesting_Tools/tree/main/SMB_Enumeration_Tools_By_Kierrr
```

## Direct Script

```bash
https://github.com/tikodjati/Pentesting_Tools/blob/main/SMB_Enumeration_Tools_By_Kierrr/SMB_Enumeration_Tools_by_Kierrr.py
```

---

# ⚙️ Requirements

## Supported Operating Systems

- Kali Linux
- Parrot OS
- Ubuntu
- Debian
- Other Linux Distributions

---

## Required Packages

Install dependencies:

```bash
sudo apt update
sudo apt install python3 smbclient samba-common-bin -y
```

Optional but recommended:

```bash
sudo apt install nmap -y
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/tikodjati/Pentesting_Tools.git
```

---

## Navigate to Tool Directory

```bash
cd Pentesting_Tools/SMB_Enumeration_Tools_By_Kierrr
```

---

## Make Script Executable

```bash
chmod +x SMB_Enumeration_Tools_by_Kierrr.py
```

---

# 🔥 Usage

## Basic Usage

```bash
python3 SMB_Enumeration_Tools_by_Kierrr.py -t <TARGET-IP>
```

---

## Example

```bash
python3 SMB_Enumeration_Tools_by_Kierrr.py -t 10.129.14.128
```

---

# 📚 Available Modules

| Module | Description |
|---|---|
| 1 | RID User Enumeration |
| 2 | Server Information |
| 3 | Domain Enumeration |
| 4 | SMB Share Enumeration |
| 5 | Share Permission Check |
| 6 | Domain User Enumeration |
| 7 | Deep Query All Users |
| 8 | Full Auto Recon |

---

# 🧪 Example Enumeration

## RID Enumeration

```bash
[+] Username   : mrb3n
[+] RID        : 0x3e8
[+] Group RID  : 0x201
```

---

## Server Information

```bash
╔══════════════════════════════════════╗
║         SERVER INFORMATION           ║
╚══════════════════════════════════════╝

[+] Target        : 10.129.14.128
[+] Server Name   : DEVSMB
[+] Platform ID   : 500
[+] OS Version    : 6.1
[+] Server Type   : 0x809a03
```

---

## SMB Share Enumeration

```bash
╔══════════════════════════════════════╗
║           SMB SHARE ENUM             ║
╚══════════════════════════════════════╝

[+] Share Name : notes
[+] Remark     : CheckIT
[+] Path       : C:\mnt\notes\
```

---

# 🛠 Technologies Used

- Python3
- rpcclient
- smbclient
- Regex Parsing
- SMB Enumeration Techniques

---

# 🎯 Use Cases

This tool is useful for:

- SMB Reconnaissance
- Null Session Enumeration
- RID Cycling
- User Enumeration
- Share Discovery
- Internal Network Recon
- Pentesting Labs
- Active Directory Enumeration

---

# ⚠️ Legal Disclaimer

This project is intended for:

- Educational purposes
- Authorized penetration testing
- Internal lab environments
- Security research

Unauthorized use against systems without explicit permission is illegal.

The developer is not responsible for misuse or damages caused by this software.

---

# 👤 Author

## Kartiko (Kierrr)

Offensive Security Enthusiast  
SMB Enumeration & Red Team Development

GitHub:

```bash
https://github.com/tikodjati
```

---

# 🩸 Kierrr Sec

> Underground SMB Reconnaissance Development Framework

---
