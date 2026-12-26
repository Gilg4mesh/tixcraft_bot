#encoding=utf-8
import os
import shutil
import tempfile
import unittest
from unittest import mock

import driver_utils


class LocateDriverTest(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        os.mkdir(os.path.join(self.root, "webdriver"))

    def tearDown(self):
        shutil.rmtree(self.root)

    def touch(self, *parts):
        path = os.path.join(self.root, "webdriver", *parts)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w").close()
        return path

    def locate(self, system, machine, which=None):
        with mock.patch.object(driver_utils.platform, "system", return_value=system), \
             mock.patch.object(driver_utils.platform, "machine", return_value=machine), \
             mock.patch.object(driver_utils.shutil, "which", return_value=which):
            return driver_utils.locate_driver(self.root, "chromedriver")

    def test_local_binary_beats_path_on_macos_arm64(self):
        path = self.touch("chromedriver")
        self.assertEqual(self.locate("Darwin", "arm64", "/usr/local/bin/chromedriver"), path)

    def test_chrome_for_testing_mac_arm64_layout(self):
        path = self.touch("chromedriver-mac-arm64", "chromedriver")
        self.assertEqual(self.locate("Darwin", "arm64"), path)

    def test_wrong_arch_layout_ignored(self):
        self.touch("chromedriver-mac-x64", "chromedriver")
        self.assertIsNone(self.locate("Darwin", "arm64"))

    def test_chrome_for_testing_mac_x64_layout(self):
        path = self.touch("chromedriver-mac-x64", "chromedriver")
        self.assertEqual(self.locate("Darwin", "x86_64"), path)

    def test_windows_exe(self):
        path = self.touch("chromedriver.exe")
        self.assertEqual(self.locate("Windows", "AMD64"), path)

    def test_path_fallback(self):
        self.assertEqual(self.locate("Darwin", "arm64", "/opt/homebrew/bin/chromedriver"), "/opt/homebrew/bin/chromedriver")

    def test_no_driver_means_selenium_manager(self):
        self.assertIsNone(self.locate("Darwin", "arm64"))


if __name__ == "__main__":
    unittest.main()
