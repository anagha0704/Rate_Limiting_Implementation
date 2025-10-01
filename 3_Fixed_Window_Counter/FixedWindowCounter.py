import time

class FixedWindowCounter:
    
    def __init__(self, window_size, max_req):
        self.window_size = window_size  # size of the window
        self.max_req = max_req          # req allowed in the window
        self.curr_window = time.time() // window_size
        self.req_count = 0

    def allow_req(self):
        curr_time = time.time()
        window = curr_time // self.window_size

        # if we've moved to the new window, reset the window and counter
        if window != self.curr_window:
            self.curr_window = window
            self.req_count = 0
        
        if self.req_count < self.max_req:
            self.req_count += 1
            return True
        return False

if __name__ == "__main__":
    limiter = FixedWindowCounter(60,5)  # 5 requests per minute

    for _ in range(10):
        print(limiter.allow_req())

    time.sleep(60)  # Wait for the window to reset
    print(limiter.allow_req())