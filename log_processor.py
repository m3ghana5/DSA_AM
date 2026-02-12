from bisect import bisect_left, bisect_right
from collections import defaultdict
from typing import List, Tuple, Optional

class LogProcessor:
    def __init__(self):
        self.times: List[int] = []
        self.msgs: List[str] = []

    def add_log(self, timestamp: int, message: str) -> None:
        """
        Assumption: logs are added in non-decreasing timestamp order.
        """
        idx = bisect_left(self.times, timestamp)
        self.times.insert(idx, timestamp)
        self.msgs.insert(idx, message)

    def get_logs(self, start_ts: int, end_ts: int) -> List[Tuple[int, str]]:
        """
        Return logs with start_ts <= timestamp <= end_ts.
        """
        l = bisect_left(self.times, start_ts)
        r = bisect_right(self.times, end_ts)
        return [(self.times[i], self.msgs[i]) for i in range(l, r)]

    def most_frequent_message(self, last_n_ms: int, now_ts: int) -> Optional[str]:
        """
        Return most frequent message in (now_ts - last_n_ms, now_ts].
        Return None if no logs in window.
        """
        start_ts = now_ts - last_n_ms + 1

        l = bisect_left(self.times, start_ts)
        r = bisect_right(self.times, now_ts)
        if l >= r:
            return None
        
        freq = defaultdict(int)
        best_msg = None
        best_count = 0

        for i in range(l, r):
            m = self.msgs[i]
            freq[m] += 1
            if freq[m] > best_count:
                best_count = freq[m]
                best_msg = m

        return best_msg

def run_tests():
    lp = LogProcessor()
    lp.add_log(1000, "error 404")
    lp.add_log(2000, "success")
    lp.add_log(3000, "error 404")
    lp.add_log(4000, "error 404")

    assert lp.get_logs(2000, 3500) == [(2000, "success"), (3000, "error 404")]
    assert lp.get_logs(0, 999) == []
    assert lp.get_logs(1000, 1000) == [(1000, "error 404")]

    # window (1500, 4000] => 2000,3000,4000
    assert lp.most_frequent_message(2500, 4000) == "error 404"

    # window (3999, 4000] => only ts=4000
    assert lp.most_frequent_message(1, 4000) == "error 404"

    # no logs
    assert lp.most_frequent_message(10, 500) is None

    # tie case (either is acceptable)
    lp2 = LogProcessor()
    lp2.add_log(100, "A")
    lp2.add_log(200, "B")
    ans = lp2.most_frequent_message(200, 200)  # window (0,200] includes both once
    assert ans in ("A", "B")

    print("✅ All tests passed")

run_tests()
