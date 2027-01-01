# tixcraft_bot
maxbot(Max的搶票機器人) help you quickly buy your tickets

# binary download
https://github.com/max32002/tixcraft_bot/releases

# how to use
https://max-everyday.com/2018/03/tixcraft-bot/

# demo
https://youtu.be/U6xGBofx-O8

# how to execute source code
1: install Selenium: <code>pip3 install selenium</code>

2: driver binary (optional with Selenium 4.6+): Selenium Manager downloads the matching ChromeDriver / geckodriver automatically.
   To use a local binary instead, put it in "webdriver/" or on PATH:
   - macOS (Apple Silicon): <code>webdriver/chromedriver</code> or <code>webdriver/chromedriver-mac-arm64/chromedriver</code>
   - macOS (Intel): <code>webdriver/chromedriver</code> or <code>webdriver/chromedriver-mac-x64/chromedriver</code>
   - Windows: <code>webdriver/chromedriver.exe</code> / <code>webdriver/geckodriver.exe</code>
   - Linux: <code>webdriver/chromedriver</code> / <code>webdriver/geckodriver</code>
   Driver downloads: http://chromedriver.chromium.org/downloads
   On macOS, if Gatekeeper blocks a downloaded driver: <code>xattr -d com.apple.quarantine webdriver/chromedriver</code>
   (Homebrew: <code>brew install --cask chromedriver</code> for Chrome, <code>brew install geckodriver</code> for Firefox.)

3: <code>python3 settings.py</code> (on macOS use Python 3; <code>brew install python-tk</code> if Tk is missing)

# selenium 4+
chrome_tixcraft.py works with both Selenium 3 and Selenium 4 and resolves the driver per OS/architecture
(macOS arm64 / x64, Linux, Windows). The Run button in settings.py launches with the same Python 3 interpreter on macOS.

# implement introduce
https://stackoverflow.max-everyday.com/2018/03/selenium-chrome-webdriver/

# suggestion 
please run this source code with high performance hardware computer and high speed + stable network.

門票的「限量」是很殘酷的，建議不要用破舊的電腦或連線不穩的手機網路來搶票，因為只要比別人慢個 0.1 秒，票可能就沒了。為了要搶到限量的票真心建議去一下網咖或找一個網路連線穩定且快的地方並使用硬體不差的電腦來搶票。
