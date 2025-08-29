import ffmpeg
import time

class Downloader:
    def download(self, url_to_download: str):
        probe = ffmpeg.probe(url_to_download)
        duration = float(probe['format']['duration'])

        start = time.time()
        (
            ffmpeg
            .input(url_to_download)
            .filter('scale', 640, 480)
            .output("out.mp4", codec="h264")
            .overwrite_output()
            .run()
        )
        end = time.time()

        return duration / (end - start) # conversion rate
