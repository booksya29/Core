import win32gui, win32con
from .ValidationData.validate_get_opened_data import OppenedAppsList


class ApplicationUse:
    def _check_hwnd(self, hwnd, result):
        if not win32gui.IsWindowVisible(hwnd):
            return
        title = win32gui.GetWindowText(hwnd)
        if title:
            result.append(title)


    def get_all_process(self):
        result = []
        win32gui.EnumWindows(self._check_hwnd, result)
        return OppenedAppsList(applications=result)

