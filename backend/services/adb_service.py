import subprocess
import json

class ADBService:
    ADB_PATH = r"C:\mobile-remote-tools\platform-tools\adb.exe"
    
    @staticmethod
    def list_devices():
        try:
            result = subprocess.run([ADBService.ADB_PATH, "devices"], capture_output=True, text=True)
            lines = result.stdout.strip().split("\n")[1:]
            devices = []
            for line in lines:
                if line.strip():
                    parts = line.split()
                    if len(parts) >= 2:
                        devices.append({
                            "id": parts[0],
                            "status": parts[1],
                            "type": "wifi" if ":" in parts[0] else "usb"
                        })
            return devices
        except Exception:
            return []

    @staticmethod
    def run_command(args):
        try:
            result = subprocess.run([ADBService.ADB_PATH] + args, capture_output=True, text=True)
            return result.stdout or result.stderr
        except Exception as e:
            return str(e)

    @staticmethod
    def pair(ip, port, code):
        return ADBService.run_command(["pair", f"{ip}:{port}", code])

    @staticmethod
    def connect(ip, port="5555"):
        return ADBService.run_command(["connect", f"{ip}:{port}"])
