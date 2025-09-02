import ffmpeg
import time

class Downloader:
    def download(self, url_to_download: str):
        probe = ffmpeg.probe(url_to_download)
        duration = float(probe["format"]["duration"])

        start = time.time()
        (
            ffmpeg
            .input(url_to_download)
            .output("out.mp4", vf="scale=-1:480", vcodec="libx264", acodec="mp3")
            .overwrite_output()
            .run()
        )
        end = time.time()

        return duration / (end - start) # conversion rate
