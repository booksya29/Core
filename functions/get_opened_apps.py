import win32gui, win32con
from .ValidationData.validate_get_opened_data import OppenedAppsList
import ctypes
from io import BytesIO
from PIL import ImageGrab

class ApplicationUse:
    def _check_hwnd(self, hwnd, result):
        if not win32gui.IsWindowVisible(hwnd):
            return
        title = win32gui.GetWindowText(hwnd)
        if title:
            result.append(title)


    async def get_all_process(self):
        result = []
        win32gui.EnumWindows(self._check_hwnd, result)
        return OppenedAppsList(applications=result)

    async def close_applications(self, hwnd):
        win32gui.PostMessage(hwnd, win32con.WM_CLOSE, 0, 0)

    async def lock_screen(self):
        ctypes.windll.user32.LockWorkStation()


    def make_screenshot(self):
        shot = ImageGrab.grab((0,0,1980,1200))
        buffer = BytesIO()
        shot.save(buffer, format="PNG")
        return buffer.getvalue()
