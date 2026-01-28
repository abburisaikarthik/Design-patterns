'''
Docstring for behavioural-designPatterns.observer

The Observer Pattern is a behavioral design pattern that establishes a one-to-many dependency between objects.
When the state of one object (the subject) changes, all its dependents (the observers) are notified and updated automatically.

This means if multiple objects are watching another object for updates, they don’t need to keep checking repeatedly. 
Instead, they get notified as soon as something changes — making the system more efficient and loosely coupled.    
'''

# Bad/Non-Pattern Implementation
class YouTubeChannel:
    def upload_new_video(self, video_title):
        # Upload the video
        print(f"Uploading: {video_title}\n")

        # Manually notify users
        print("Sending email to user1@example.com")
        print("Pushing in-app notification to user3@example.com")

def main():
    # Create a channel and upload a new video
    channel = YouTubeChannel()
    channel.upload_new_video("Design Patterns in Python")

if __name__ == "__main__":
    main()

# Good/Pattern Implementation
from abc import ABC, abstractmethod

# ==============================
# Observer Interface
# ==============================
class Subscriber(ABC):
    @abstractmethod
    def update(self, video_title):
        pass

# ==============================
# Concrete Observer: Email
# ==============================
class EmailSubscriber(Subscriber):
    def __init__(self, email):
        self.email = email

    def update(self, video_title):
        print(f"Email sent to {self.email}: New video uploaded - {video_title}")

# ==============================
# Concrete Observer: Mobile App
# ==============================
class MobileAppSubscriber(Subscriber):
    def __init__(self, username):
        self.username = username

    def update(self, video_title):
        print(f"In-app notification for {self.username}: New video - {video_title}")

# ==============================
# Subject Interface
# ==============================
class Channel(ABC):
    @abstractmethod
    def subscribe(self, subscriber):
        pass

    @abstractmethod
    def unsubscribe(self, subscriber):
        pass

    @abstractmethod
    def notify_subscribers(self, video_title):
        pass

# ==============================
# Concrete Subject: YouTubeChannel
# ==============================
class YouTubeChannel(Channel):
    def __init__(self, channel_name):
        self.channel_name = channel_name
        self.subscribers = []

    def subscribe(self, subscriber):
        self.subscribers.append(subscriber)

    def unsubscribe(self, subscriber):
        self.subscribers.remove(subscriber)

    def notify_subscribers(self, video_title):
        for subscriber in self.subscribers:
            subscriber.update(video_title)

    # Simulates video upload and triggers notifications
    def upload_video(self, video_title):
        print(f"{self.channel_name} uploaded: {video_title}\n")
        self.notify_subscribers(video_title)

# ==============================
# Client Code
# ==============================
def main():
    tuf = YouTubeChannel("takeUforward")

    # Add subscribers
    tuf.subscribe(MobileAppSubscriber("raj"))
    tuf.subscribe(EmailSubscriber("rahul@example.com"))

    # Upload video and notify all observers
    tuf.upload_video("observer-pattern")

if __name__ == "__main__":
    main()
