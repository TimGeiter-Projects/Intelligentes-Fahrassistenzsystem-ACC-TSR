from threading import Thread
import urllib.request
import urllib.error
from fasimo.platform import PlatformCapability

class WebRequests(PlatformCapability):

    TEST_URLS = [
        "http://clients3.google.com/generate_204",
        "http://www.gstatic.com/generate_204",
        "http://www.msftconnecttest.com/connecttest.txt",
    ]

    def __init__(self):
        super().__init__()

    def get_name(self) -> str:
        return "WebRequests"

    def test_internet_connection(self) -> bool:
        for url in self.TEST_URLS:
            try:
                with urllib.request.urlopen(url, timeout=5) as response:
                    if 200 <= response.getcode() < 400:
                        return True
            except (urllib.error.URLError, urllib.error.HTTPError, ValueError, TimeoutError):
                continue
        return False

    def request_page(self, url: str) -> str:
        try:
            with urllib.request.urlopen(url) as response:
                charset = response.headers.get_content_charset()
                content = response.read()
                if charset:
                    return content.decode(charset, errors="replace")
                return content.decode("utf-8", errors="replace")
        except (urllib.error.URLError, urllib.error.HTTPError, ValueError):
            return str(url)
        
    def initialize(self, platform:"Platform") -> None:
        pass

    def shutdown(self, platform:"Platform") -> None:
        pass
