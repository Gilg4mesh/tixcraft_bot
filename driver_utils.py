#encoding=utf-8
import os
import platform
import shutil


def locate_driver(app_root, name):
    """Return the local/PATH driver binary, or None to let Selenium Manager resolve it."""
    system = platform.system().lower()
    machine = platform.machine().lower()
    exe = name + (".exe" if system == "windows" else "")
    webdriver_dir = os.path.join(app_root, "webdriver")

    candidates = []
    if system == "darwin":
        arch = "arm64" if machine in ("arm64", "aarch64") else "x64"
        # Chrome for Testing zip layout: chromedriver-mac-arm64/chromedriver
        candidates.append(os.path.join(webdriver_dir, "%s-mac-%s" % (name, arch), name))
    candidates.append(os.path.join(webdriver_dir, exe))

    for path in candidates:
        if os.path.isfile(path):
            return path
    return shutil.which(exe)
