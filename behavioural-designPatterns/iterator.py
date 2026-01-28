'''
Docstring for behavioural-designPatterns.iterator
The Iterator Pattern is a behavioral design pattern that entrusts the traversal behavior 
of a collection to a separate design object. It traverses the elements without exposing the underlying operations.

This means whether your collection is an array, a list, a tree, or something custom, you can use an iterator to traverse it in a 
consistent manner,one element at a time, without worrying about how the data is stored or managed internally.
''' 

# Bad/Non-Pattern Implementation
class Video:
    def __init__(self, title):
        self.title = title

    def get_title(self):
        return self.title


class YouTubePlaylist:
    def __init__(self):
        self.videos = []

    def add_video(self, video):
        self.videos.append(video)

    def get_videos(self):
        return self.videos

# Client Code
if __name__ == "__main__":
    playlist = YouTubePlaylist()
    playlist.add_video(Video("LLD Tutorial"))
    playlist.add_video(Video("System Design Basics"))

    # Iterate and print video titles
    for video in playlist.get_videos():
        print(video.get_title())

'''
In the above non-pattern implementation, the client code directly accesses the internal list of videos in the YouTubePlaylist class.
This is a violation of the Iterator Pattern because the client code is tightly coupled to the internal implementation of the YouTubePlaylist class.
'''
# Good/Pattern Implementation

# ========== Video class representing a single video ==========
class Video:
    def __init__(self, title):
        self.title = title

    def get_title(self):
        return self.title


# ========== YouTubePlaylist class (Aggregate) ==========
class YouTubePlaylist:
    def __init__(self):
        self.videos = []

    # Method to add video to playlist
    def add_video(self, video):
        self.videos.append(video)

    # Method to expose internal video list 
    def get_videos(self):
        return self.videos


# ========== Iterator interface ==========
class PlaylistIterator:
    def has_next(self):
        raise NotImplementedError

    def next(self):
        raise NotImplementedError


# ========== Concrete Iterator class ==========
class YouTubePlaylistIterator(PlaylistIterator):
    def __init__(self, videos):
        self.videos = videos
        self.position = 0

    # Check if more videos are left to iterate
    def has_next(self):
        return self.position < len(self.videos)

    # Return the next video in sequence
    def next(self):
        if self.has_next():
            video = self.videos[self.position]
            self.position += 1
            return video
        return None


# ========== Main method (Client code) ==========
if __name__ == "__main__":
    # Create a playlist and add videos
    playlist = YouTubePlaylist()
    playlist.add_video(Video("LLD Tutorial"))
    playlist.add_video(Video("System Design Basics"))

    # Client directly creates the iterator using internal list (not ideal)
    iterator = YouTubePlaylistIterator(playlist.get_videos())

    # Use the iterator to loop through the playlist
    while iterator.has_next():
        print(iterator.next().get_title())
