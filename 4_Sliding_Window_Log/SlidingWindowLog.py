import time
from collections import deque

class SlidingWindowLog:

    def __init__(self, window_size, max_req):
        self.window_size = window_size
        self.max_req = max_req
        self.req_log = deque()

    def allow_request(self):
        now = time.time()

        while self.req_log and now - self.req_log[0] >= self.window_size:
            self.req_log.popleft()

        if len(self.req_log) < self.max_req:
            self.req_log.append(now)
            return True
        return False
    
if __name__ == "__main__":

    limiter = SlidingWindowLog(60, 5)  # 5 requests per minute

    for _ in range(10):
        print(limiter.allow_request())
        time.sleep(0.1) 

    time.sleep(60)
    print(limiter.allow_request())