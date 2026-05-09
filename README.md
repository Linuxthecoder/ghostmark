<div align="center">

```
   ________  ______  ___________________  ___  ___    ____  __ __
  / ____/ / / / __ \/ ___/_  __/ ____/  |/  / /   |  / __ \/ //_/
 / / __/ /_/ / / / /\__ \ / / / __/ / /|_/ / / /| | / /_/ / ,<   
/ /_/ / __  / /_/ /___/ // / / /___/ /  / / / ___ |/ _, _/ /| |  
\____/_/ /_/\____//____//_/ /_____/_/  /_/ /_/  |_/_/ |_/_/ |_|

```

**Open Source Intelligence. Reimagined.**

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-informational?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-red?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)
![Author](https://img.shields.io/badge/Author-ByteSpecter-blueviolet?style=flat-square)

</div>

---

> *"Information is the most powerful weapon. Reconnaissance is the first step."*

**GHOSTMARK** is a fast, multi-threaded OSINT suite for username reconnaissance and email intelligence. Built for researchers, security professionals, and anyone who needs answers fast — no fluff, no bloat.

---

## 🛠 What it does

| Module | What you get |
|--------|-------------|
| 🔍 **Username Hunt** | Scan 30+ platforms concurrently — social media, tech, creative, forums |
| 📧 **Email Intel** | Breach detection, Gravatar identity linking, MX record validation |
| ⚡ **Speed** | ThreadPoolExecutor-powered — results in seconds, not minutes |
| 🧠 **Smart** | Handles redirects, honeypot pages, and custom 404s to cut false positives |

---

## 🚀 Installation

```bash
git clone https://github.com/Linuxthecoder/ghostmark.git
cd ghostmark
pip install -r requirements.txt
```

> Requires Python 3.8+ — works on Linux, Windows, and macOS.

---

## 📖 Usage

```bash
python main.py [OPTIONS]
```

| Flag | Description |
|------|-------------|
| `-u`, `--username` | Hunt a username across 30+ sites |
| `-e`, `--email` | Run full email analysis (breach check + MX + Gravatar) |
| `-a`, `--api` | Set HaveIBeenPwned API key for deep breach lookup |
| `-h`, `--help` | Show help |

### Practical Examples

```bash
# Username recon
python main.py -u "target_handle"

# Email analysis (free tier via LeakCheck.io)
python main.py -e "target@example.com"

# Deep email analysis (HaveIBeenPwned)
python main.py -e "target@example.com" -a YOUR_HIBP_KEY
```

---

## 🧠 Email Intel: How Breach Detection Works

GHOSTMARK uses a **hybrid model** — free tier first, paid tier for depth:

```mermaid
graph TD
    A[Email Input] --> B[LeakCheck.io]
    A --> C[Gravatar Lookup]
    A --> D[MX Validation]
    B --> E{Found?}
    E -- Yes --> F[Display Source List]
    A --> G[HaveIBeenPwned API]
    G --> H[Deep Breach Data]
```

---

## 🐧 Platform Notes

- **Linux** — shebang support included, run directly with `./main.py`
- **Windows** — ASCII-safe rendering, no encoding errors
- **Both** — no asyncio event loop complexity, pure threading

---

## ⚖️ Disclaimer

GHOSTMARK is intended for **educational use and authorized security research only**. Do not use this tool against systems or individuals without explicit permission. The author accepts no responsibility for misuse.

---

<div align="center">

Built by [ByteSpecter](https://github.com/Linuxthecoder) | [MIT License](LICENSE) | [Contributing](CONTRIBUTING.md)

</div>
