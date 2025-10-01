import time

class SlidingWindowCounter:

    def __init__(self, window_size, max_req):
        self.window_size = window_size
        self.max_req = max_req
        self.curr_window = time.time() // window_size
        self.req_count = 0
        self.prev_count = 0

    def allow_req(self):
        now = time.time()
        window = now // self.window_size

        # If we've moved to a new window, update the counts
        if window != self.curr_window:
            self.prev_count = self.req_count
            self.req_count = 0
            self.curr_window = window
        
        window_elapsed = (now % self.window_size) / self.window_size
        threshold = self.prev_count * (1 - window_elapsed) + self.req_count

        if threshold < self.max_req:
            self.req_count += 1
            return True
        return False

if __name__ == "__main__":

    limiter = SlidingWindowCounter(60, 5)  # 5 requests per minute

    for _ in range(10):
        print(limiter.allow_req())
        time.sleep(0.1) 

    time.sleep(60)
    print(limiter.allow_req())