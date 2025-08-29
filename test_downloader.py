import pytest
from downloader import Downloader

@pytest.mark.parametrize("file", [
    "test_10m.avi",
    "test_30m.avi",
    "test_1h.avi",
    "test_2h.avi",
    "test_3h.avi"
])

class TestDownloader:
    def test_average_rate(self):
        dl = Downloader()
        files = ["test_10m.avi", "test_30m.avi", "test_1h.avi", "test_2h.avi", "test_3h.avi"]
        rates = [dl.download(f) for f in files]
        avg = sum(rates) / len(rates)
        assert avg > 0
        print(f"Average rate = {avg:.2f}x realtime")
