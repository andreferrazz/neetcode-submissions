class Twitter:

    def __init__(self):
        self.users = dict()
        self.tweets = []

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.append((userId, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        feed = []
        followees = self.users.get(userId, [])
        for tweet in reversed(self.tweets):
            if tweet[0] == userId or tweet[0] in followees:
                feed.append(tweet[1])
            if len(feed) == 10:
                break
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.users.setdefault(followerId, set())
        followees = self.users.get(followerId)
        followees.add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        followees = self.users.get(followerId, set())
        followees.discard(followeeId)
