'''
Docstring for structural-designPatterns.proxy

The Proxy Pattern is a structural design pattern that provides a surrogate or placeholder for another object to control access to it.

It allows you to create a virtual interface to an existing object, while providing some additional functionality or behavior.
'''

# Bad / violation of Proxy Pattern

# ========== RealVideoDownloader Class ==========
class RealVideoDownloader:
    def download_video(self, video_url):
        # caching logic missing
        # filtering logic missing
        # access logic missing
        print(f"Downloading video from URL: {video_url}")
        content = f"Video content from {video_url}"
        print(f"Downloaded Content: {content}")
        return content

# ================ Main Function ===================
if __name__ == "__main__":
    print("User 1 tries to download the video.")
    downloader1 = RealVideoDownloader()
    downloader1.download_video("https://video.com/proxy-pattern")

    print()

    print("User 2 tries to download the same video again.")
    downloader2 = RealVideoDownloader()
    downloader2.download_video("https://video.com/proxy-pattern")

'''
let's say if we want to cache the video content and filter it before returning it to the user.
In this case, we can use the Proxy pattern to create a virtual interface to the RealVideoDownloader class and 
provide the caching and filtering logic without modifying the RealVideoDownloader class.
'''

# Good implementation of Proxy Pattern


from abc import ABC, abstractmethod

# ========== Interface ==========
class VideoDownloader(ABC):
    @abstractmethod
    def download_video(self, video_url):
        pass

# ========== RealVideoDownloader Class ==========
class RealVideoDownloader(VideoDownloader):
    def download_video(self, video_url):
        print(f"Downloading video from URL: {video_url}")
        return f"Video content from {video_url}"

# =============== Proxy With Cache ====================
class CachedVideoDownloader(VideoDownloader):
    def __init__(self):
        self.real_downloader = RealVideoDownloader()
        self.cache = {}

    def download_video(self, video_url):
        if video_url in self.cache:
            print(f"Returning cached video for: {video_url}")
            return self.cache[video_url]

        print("Cache miss. Downloading...")
        video = self.real_downloader.download_video(video_url)
        self.cache[video_url] = video
        return video

# ================ Main ===================
if __name__ == "__main__":
    cache_video_downloader = CachedVideoDownloader()

    print("User 1 tries to download the video.")
    cache_video_downloader.download_video("https://video.com/proxy-pattern")

    print()

    print("User 2 tries to download the same video again.")
    cache_video_downloader.download_video("https://video.com/proxy-pattern")
