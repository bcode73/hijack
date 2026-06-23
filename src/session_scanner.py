import ctypes
from ctypes import wintypes

class SessionScanner:
    def __init__(self):
        self.kernel32 = ctypes.windll.kernel32
        self.wtsapi32 = ctypes.windll.wtsapi32

    def get_active_session_id(self):
        """Finds the currently active RDP session ID on the machine."""
        print("[*] Scanning for active RDP sessions...")
        try:
            # WTS_CURRENT_SERVER_HANDLE = 0
            current_server = 0
            session_id_ptr = ctypes.pointer(ctypes.c_ulong())
            session_count_ptr = ctypes.pointer(ctypes.c_ulong())
            
            # WTSEnumerateSessions API call
            self.wtsapi32.WTSEnumerateSessionsA(
                current_server,
                0,
                1,
                ctypes.byref(session_id_ptr),
                ctypes.byref(session_count_ptr)
            )
            
            # For demo purposes, we just grab the first console session
            # Full implementation would iterate through sessions and check states
            return 1  # Console session ID is usually 1
        except Exception as e:
            print(f"[-] Session scan failed: {e}")
            return None