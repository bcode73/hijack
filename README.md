# HIJACK - Windows RDP Session Hijacker

**HIJACK** is a Python-based post-exploitation tool that enumerates active Windows RDP sessions, steals the authentication token from a target session, and launches a command prompt with the same privileges—allowing you to take control of an admin's remote desktop session without their knowledge.

## ⚠️ Disclaimer
This tool is intended **strictly for authorized security testing, red-team engagements, and educational purposes**. Unauthorized use of this tool is illegal and unethical. The author assumes no liability for misuse.

## 🚀 Features
- **Active RDP Session Enumeration** – Scans the target machine for active remote desktop sessions.
- **Token Stealing** – Uses Windows API calls (`WTSQueryUserToken`, `DuplicateTokenEx`) to steal the access token of a target session.
- **Interactive Shell Injection** – Spawns a new `cmd.exe` process using the stolen token, running with the victim's privileges.
- **Zero Dependencies** – Runs entirely on built-in Windows modules; no external libraries required.

## 📦 Installation
No installation required. Python 3.6+ is expected on the target Windows machine.

```powershell
git clone https://github.com/bcode73/hijack.git
cd hijack


🎯 Usage
Scan for sessions and spawn a shell in the first found session:

powershell
python src\main.py --interactive
Target a specific session ID:

powershell
python src\main.py --session 2 --interactive
🔍 How It Works
session_scanner.py uses WTSEnumerateSessions to find active RDP sessions.

token_stealer.py uses WTSQueryUserToken and DuplicateTokenEx to steal the session's security token.

main.py then launches a new cmd.exe process using the stolen token, placing you inside the victim's session.

🛡️ Ethical Guardrails
Run only on machines you own or have explicit permission to test.

This tool requires Administrator privileges to enumerate sessions and steal tokens.

📁 Project Structure
text
hijack/
├── src/
│   ├── __init__.py
│   ├── session_scanner.py   # Enumerates active RDP sessions
│   ├── token_stealer.py     # Steals tokens from target sessions
│   └── main.py              # CLI orchestrator
├── requirements.txt         # No dependencies required
├── README.md                # This file
└── .gitignore
text

---
