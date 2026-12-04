# 🟢 DNH Hacking Lab - Termux & Linux Edition

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Platform](https://img.shields.io/badge/Platform-Termux%20%7C%20Linux%20%7C%20Windows-green?style=for-the-badge)
![Version](https://img.shields.io/badge/Version-v3.3-brightgreen?style=for-the-badge)

**DNH Hacking Lab** is a powerful, all-in-one, non-root Python hacking toolkit designed specifically for mobile devices (Termux) and Linux systems. It features a stylish Matrix Green Hacker theme and comes packed with essential web penetration testing tools.

> ⚠️ **DISCLAIMER:** This tool is for **educational purposes only**. Use it only on your own labs or targets you have explicit written permission to test. The developer is not responsible for any illegal use.

---

## 📢 Join Our Community
**Telegram Channel:** [Dark Net Hacker (DNH)](https://t.me/Dark_Net_Hackerr)  
Stay updated with the latest tools, updates, and hacking tutorials!

---

## 🚀 Features

- 🕵️ **Admin Panel Finder**: A fast, 60-thread scanner that only shows **200 OK** responses. It automatically filters out junk paths and skips invalid directories.
- 🛡️ **Vulnerability Scanner**: Scans single URLs or a list of URLs from a `.txt` file. It finds the Real IP address, checks for Open Directories, missing Security Headers, exposed files, and scans open Ports.
- 💀 **Deface Page Maker**: Generates 6 stunning HTML deface pages (Neon Green, Matrix Rain, Green Glitch, Red Skull, Anonymous, Cyberpunk).
- 🛠️ **Toolkit Manager (19 Tools)**: Easily install and launch top hacking tools with built-in command examples.

### 🧰 Included Tools in Toolkit:
`SQLMap` • `Nmap` • `WPScan` • `Hydra` • `Metasploit` • `Dirsearch` • `Subfinder` • `Gobuster` • `Nikto` • `WhatWeb` • `Nuclei` • `ffuf` • `Wfuzz` • `XSStrike` • `Commix` • `theHarvester` • `WAFW00F` • `httpx` • `Proot Kali/Ubuntu/NetHunter`

---

## 📥 Installation Guide

### Step 1: Clone the Repository
First, open your terminal and clone this repository using Git:
```bash
clear && git clone https://github.com/Dark-Net-Hacker/dnh-hacking-lab.git && cd dnh-hacking-lab && python dnh-lab.py
```

📱 For Termux (Android)

If you are using Termux on your phone, run these commands:

```bash
# Update packages
pkg update && pkg upgrade -y

# Install Python and Git
pkg install python git -y

# Install required Python libraries
pip install requests colorama

# Run the tool
python dnh-lab.py
```

🐧 For Linux (Ubuntu / Debian / Kali)

If you are using a Linux distribution, run these commands:

```bash
# Update packages
sudo apt update && sudo apt upgrade -y

# Install Python and pip
sudo apt install python3 python3-pip git -y

# Install required Python libraries
pip3 install requests colorama

# Run the tool
python3 dnh-lab.py
```

🪟 For Windows (10 / 11)

For the best experience, it is recommended to use WSL (Windows Subsystem for Linux). 
If you want to run it natively on Windows:

1. Install Python for Windows (Make sure to check "Add Python to PATH").
2. Install Git for Windows.
3. Open Command Prompt (CMD) or PowerShell and run:

```cmd
git clone https://github.com/Dark-Net-Hacker/dnh-hacking-lab.git
cd dnh-hacking-lab
pip install requests colorama
python dnh-lab.py
```

---

🕹️ How to Use

Once you run python dnh-lab.py, the main menu will appear:

1. Admin Panel Finder:
   · Note: To use this, you must open dnh-lab.py in a text editor, find the ADMIN_PATHS list at the top, and add your target paths (e.g., 'admin', 'login.php', 'panel/').
2. Vulnerability Scanner:
   · Enter a single URL (e.g., http://example.com) OR enter the name of a text file (e.g., urls.txt) containing a list of websites to scan them all at once.
3. Deface Page Maker:
   · Choose a theme, enter your hacker name, and it will generate an index.html file for your lab.
4. Hacking Toolkit:
   · Select a tool from the list. If it is not installed, the lab will ask you to install it automatically. It also provides common command examples so you know how to use it.

---

🛠️ Built With

· Python 3
· Requests - For HTTP requests.
· Colorama - For terminal colors.

👨‍💻 Connect with Developer

Dark Net Hacker (DNH)

· GitHub: @Dark-Net-Hacker
· Telegram: https://t.me/Dark_Net_Hackerr

---

Stay Sharp. Hack Ethically. 🟢

```

### How to add this to GitHub:
1. Go to your GitHub repository.
2. Click on **"Add file"** -> **"Create new file"**.
3. Name the file **`README.md`**.
4. Paste the entire code block above into the editor.
5. Click **"Commit changes"**. 

Your repository is now fully documented and ready to share!
