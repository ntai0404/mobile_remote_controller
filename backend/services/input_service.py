import subprocess

class InputService:
    @staticmethod
    def tap(x, y, device_id=None):
        cmd = ["shell", "input", "tap", str(x), str(y)]
        if device_id:
            cmd = ["-s", device_id] + cmd
        return InputService._run_adb(cmd)

    @staticmethod
    def swipe(x1, y1, x2, y2, duration=300, device_id=None):
        cmd = ["shell", "input", "swipe", str(x1), str(y1), str(x2), str(y2), str(duration)]
        if device_id:
            cmd = ["-s", device_id] + cmd
        return InputService._run_adb(cmd)

    @staticmethod
    def keyevent(keycode, device_id=None):
        cmd = ["shell", "input", "keyevent", str(keycode)]
        if device_id:
            cmd = ["-s", device_id] + cmd
        return InputService._run_adb(cmd)

    @staticmethod
    def text(text, device_id=None):
        cmd = ["shell", "input", "text", text]
        if device_id:
            cmd = ["-s", device_id] + cmd
        return InputService._run_adb(cmd)

    @staticmethod
    def _run_adb(args):
        try:
            subprocess.run(["adb"] + args, capture_output=True)
            return True
        except Exception:
            return False
