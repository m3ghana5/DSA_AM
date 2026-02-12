from collections import deque, defaultdict

class RateLimiter:
    def __init__(self, limit: int, window_size: int = 60):
        self.limit = limit
        self.window_size = window_size
        self.requests = defaultdict(deque)

    def allow_request(self, ip: str, timestamp: int) -> bool:
        q = self.requests[ip]

        while q and q[0] <= timestamp - self.window_size:
            q.popleft()

        if len(q) >= self.limit:
            return False
        
        q.append(timestamp)
        return True

def run_tests():
    rl = RateLimiter(3, 60)

    assert rl.allow_request("ip", 0) is True
    assert rl.allow_request("ip", 10) is True
    assert rl.allow_request("ip", 20) is True
    assert rl.allow_request("ip", 30) is False
    assert rl.allow_request("ip", 61) is True

    rl2 = RateLimiter(2, 10)
    assert rl2.allow_request("A", 1) is True
    assert rl2.allow_request("B", 1) is True
    assert rl2.allow_request("A", 2) is True
    assert rl2.allow_request("A", 3) is False
    assert rl2.allow_request("A", 12) is True

    print("✅ All tests passed")

run_tests()
