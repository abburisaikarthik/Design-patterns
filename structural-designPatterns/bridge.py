'''
Docstring for structural-designPatterns.bridge

The Bridge Pattern is a structural design pattern that decouples an object's interface from its implementation.

It allows you to define an interface (the Abstraction) that can be implemented by different implementations (the Implementor), 
ensuring that the Abstraction and Implementor are decoupled and can be used interchangeably.
'''

# Bad / violation of Bridge Pattern
from abc import ABC, abstractmethod

# ======= Interface for video quality =======
class PlayQuality(ABC):
    @abstractmethod
    def play(self, title):
        pass

# Each class here represents a combination of platform and quality
class WebHDPlayer(PlayQuality):
    def play(self, title):
        # Web player plays in HD
        print(f"Web Player: Playing {title} in HD")

class MobileHDPlayer(PlayQuality):
    def play(self, title):
        # Mobile player plays in HD
        print(f"Mobile Player: Playing {title} in HD")

class SmartTVUltraHDPlayer(PlayQuality):
    def play(self, title):
        # Smart TV plays in Ultra HD
        print(f"Smart TV: Playing {title} in ultra HD")

class Web4KPlayer(PlayQuality):
    def play(self, title):
        # Web player plays in 4K
        print(f"Web Player: Playing {title} in 4K")

# ============ Main logic ================
if __name__ == "__main__":
    player = WebHDPlayer()
    player.play("Interstellar")

''' 
what if we want play web in 4k quality then we have to create another class instead of modifying the existing class
we can use bridge pattern to decouple the interface and implementation
'''
from abc import ABC, abstractmethod

# ======== Implementor Interface =========
class VideoQuality(ABC):
    @abstractmethod
    def load(self, title):
        pass

# ============ Concrete Implementors ==============
class SDQuality(VideoQuality):
    def load(self, title):
        print(f"Streaming {title} in SD Quality")

class HDQuality(VideoQuality):
    def load(self, title):
        print(f"Streaming {title} in HD Quality")

class UltraHDQuality(VideoQuality):
    def load(self, title):
        print(f"Streaming {title} in 4K Ultra HD Quality")

# ========== Abstraction ==========
class VideoPlayer(ABC):
    def __init__(self, quality: VideoQuality):
        self.quality = quality

    @abstractmethod
    def play(self, title):
        pass

# =========== Refined Abstractions ==============
class WebPlayer(VideoPlayer):
    def play(self, title):
        print("Web Platform:")
        self.quality.load(title)

class MobilePlayer(VideoPlayer):
    def play(self, title):
        print("Mobile Platform:")
        self.quality.load(title)

# Client Code
if __name__ == "__main__":
    # Playing on Web with HD Quality
    player1 = WebPlayer(HDQuality())
    player1.play("Interstellar")

    # Playing on Mobile with Ultra HD Quality
    player2 = MobilePlayer(UltraHDQuality())
    player2.play("Inception")
