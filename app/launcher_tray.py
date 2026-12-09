"""Native Windows notification icon; its callbacks run on Tk's GUI thread."""

import ctypes
import os
from collections import deque
from ctypes import wintypes as win


class NativeTray:
    def __init__(self, icon_path):
        if os.name != "nt":
            raise OSError("The notification icon requires Windows")
        self.actions = deque()
        self.active = False
        self.window = None
        self.icon = None
        self.atom = None
        self.close_label = "Close NetGuard"
        self.user = ctypes.WinDLL("user32", use_last_error=True)
        self.shell = ctypes.WinDLL("shell32", use_last_error=True)
        self.kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        callback_type = ctypes.WINFUNCTYPE(
            ctypes.c_ssize_t, win.HWND, win.UINT, win.WPARAM, win.LPARAM
        )

        class WindowClass(ctypes.Structure):
            _fields_ = [
                ("style", win.UINT),
                ("procedure", callback_type),
                ("class_extra", ctypes.c_int),
                ("window_extra", ctypes.c_int),
                ("instance", win.HINSTANCE),
                ("icon", win.HICON),
                ("cursor", win.HANDLE),
                ("background", win.HBRUSH),
                ("menu", win.LPCWSTR),
                ("name", win.LPCWSTR),
            ]

        class Guid(ctypes.Structure):
            _fields_ = [
                ("data1", win.DWORD),
                ("data2", win.WORD),
                ("data3", win.WORD),
                ("data4", ctypes.c_ubyte * 8),
            ]

        class IconData(ctypes.Structure):
            _fields_ = [
                ("size", win.DWORD),
                ("window", win.HWND),
                ("identifier", win.UINT),
                ("flags", win.UINT),
                ("message", win.UINT),
                ("icon", win.HICON),
                ("tip", win.WCHAR * 128),
                ("state", win.DWORD),
                ("state_mask", win.DWORD),
                ("info", win.WCHAR * 256),
                ("version", win.UINT),
                ("info_title", win.WCHAR * 64),
                ("info_flags", win.DWORD),
                ("guid", Guid),
                ("balloon_icon", win.HICON),
            ]

        signatures = {
            "DefWindowProcW": ([win.HWND, win.UINT, win.WPARAM, win.LPARAM], ctypes.c_ssize_t),
            "RegisterClassW": ([ctypes.POINTER(WindowClass)], win.WORD),
            "UnregisterClassW": ([win.LPCWSTR, win.HINSTANCE], win.BOOL),
            "CreateWindowExW": (
                [
                    win.DWORD,
                    win.LPCWSTR,
                    win.LPCWSTR,
                    win.DWORD,
                    ctypes.c_int,
                    ctypes.c_int,
                    ctypes.c_int,
                    ctypes.c_int,
                    win.HWND,
                    win.HMENU,
                    win.HINSTANCE,
                    win.LPVOID,
                ],
                win.HWND,
            ),
            "DestroyWindow": ([win.HWND], win.BOOL),
            "LoadImageW": (
                [win.HINSTANCE, win.LPCWSTR, win.UINT, ctypes.c_int, ctypes.c_int, win.UINT],
                win.HANDLE,
            ),
            "DestroyIcon": ([win.HICON], win.BOOL),
            "CreatePopupMenu": ([], win.HMENU),
            "AppendMenuW": ([win.HMENU, win.UINT, ctypes.c_size_t, win.LPCWSTR], win.BOOL),
            "DestroyMenu": ([win.HMENU], win.BOOL),
            "GetCursorPos": ([ctypes.POINTER(win.POINT)], win.BOOL),
            "SetForegroundWindow": ([win.HWND], win.BOOL),
            "TrackPopupMenu": (
                [
                    win.HMENU,
                    win.UINT,
                    ctypes.c_int,
                    ctypes.c_int,
                    ctypes.c_int,
                    win.HWND,
                    ctypes.c_void_p,
                ],
                win.BOOL,
            ),
            "PostMessageW": ([win.HWND, win.UINT, win.WPARAM, win.LPARAM], win.BOOL),
            "RegisterWindowMessageW": ([win.LPCWSTR], win.UINT),
        }
        for name, (arguments, result) in signatures.items():
            function = getattr(self.user, name)
            function.argtypes, function.restype = arguments, result
        self.kernel.GetModuleHandleW.argtypes = [win.LPCWSTR]
        self.kernel.GetModuleHandleW.restype = win.HMODULE
        self.shell.Shell_NotifyIconW.argtypes = [win.DWORD, ctypes.POINTER(IconData)]
        self.shell.Shell_NotifyIconW.restype = win.BOOL
        self.instance = self.kernel.GetModuleHandleW(None)
        self.class_name = f"NetGuardTray-{os.getpid()}-{id(self)}"
        self.taskbar_created = self.user.RegisterWindowMessageW("TaskbarCreated")
        self.callback = callback_type(self._message)
        window_class = WindowClass()
        window_class.procedure = self.callback
        window_class.instance = self.instance
        window_class.name = self.class_name
        try:
            self.atom = self.user.RegisterClassW(ctypes.byref(window_class))
            if not self.atom:
                raise ctypes.WinError(ctypes.get_last_error())
            self.window = self.user.CreateWindowExW(
                0,
                self.class_name,
                "NetGuard AI background",
                0,
                0,
                0,
                0,
                0,
                None,
                None,
                self.instance,
                None,
            )
            if not self.window:
                raise ctypes.WinError(ctypes.get_last_error())
            self.icon = self.user.LoadImageW(None, str(icon_path), 1, 0, 0, 0x10 | 0x40)
            if not self.icon:
                raise ctypes.WinError(ctypes.get_last_error())
            self.data = IconData()
            self.data.size = ctypes.sizeof(IconData)
            self.data.window, self.data.identifier = self.window, 1
            self.data.flags, self.data.message = 1 | 2 | 4 | 0x80, 0x8001
            self.data.icon, self.data.tip = self.icon, "NetGuard AI"
            if not self.shell.Shell_NotifyIconW(0, ctypes.byref(self.data)):
                raise OSError("Windows could not add the NetGuard notification icon")
            self.data.version = 4
            self.shell.Shell_NotifyIconW(4, ctypes.byref(self.data))
            self.active = True
        except OSError:
            self.close()
            raise

    def _message(self, window, message, parameter, detail):
        if message == 0x8001:
            event = detail & 0xFFFF
            if event in {0x203, 0x401}:  # Double-click or keyboard selection.
                self.actions.append("open")
            elif event in {0x205, 0x7B}:  # Mouse or keyboard context menu.
                self._menu(window)
            return 0
        if self.taskbar_created and message == self.taskbar_created and self.active:
            if not self.shell.Shell_NotifyIconW(0, ctypes.byref(self.data)):
                self.active = False
                self.actions.append("show")
            else:
                self.shell.Shell_NotifyIconW(4, ctypes.byref(self.data))
            return 0
        return self.user.DefWindowProcW(window, message, parameter, detail)

    def _menu(self, window):
        menu = self.user.CreatePopupMenu()
        if not menu:
            self.actions.append("show")
            return
        try:
            self.user.AppendMenuW(menu, 0, 1, "Open NetGuard")
            self.user.AppendMenuW(menu, 0, 2, "Setup help")
            self.user.AppendMenuW(menu, 0x800, 0, None)
            self.user.AppendMenuW(menu, 0, 3, self.close_label)
            point = win.POINT()
            if not self.user.GetCursorPos(ctypes.byref(point)):
                self.actions.append("show")
                return
            self.user.SetForegroundWindow(window)
            selected = self.user.TrackPopupMenu(
                menu, 0x100 | 0x2, point.x, point.y, 0, window, None
            )
            self.user.PostMessageW(window, 0, 0, 0)
            if selected in {1, 2, 3}:
                self.actions.append({1: "open", 2: "help", 3: "close"}[selected])
        finally:
            self.user.DestroyMenu(menu)

    def poll(self):
        pending = list(self.actions)
        self.actions.clear()
        return pending

    def close(self):
        if self.active:
            self.shell.Shell_NotifyIconW(2, ctypes.byref(self.data))
            self.active = False
        if self.window:
            self.user.DestroyWindow(self.window)
            self.window = None
        if self.icon:
            self.user.DestroyIcon(self.icon)
            self.icon = None
        if self.atom:
            self.user.UnregisterClassW(self.class_name, self.instance)
            self.atom = None
