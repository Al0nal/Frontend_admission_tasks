class RecentCounter:
    def __init__(self):
        self.requests = []

    def ping(self, t):
        self.requests.append(t)
        while self.requests and self.requests[0] < t - 3000:
            self.requests.pop(0)
        return len(self.requests)

rc = RecentCounter()
print(rc.ping(1))
print(rc.ping(100))
print(rc.ping(3001))
print(rc.ping(3002))
