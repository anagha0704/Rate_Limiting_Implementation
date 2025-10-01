from collections import deque
import time

class LeakyBucket:

    def __init__(self, capacity, leak_rate):
        self.capacity = capacity    # max number of requests bucket can hold
        self.leak_rate = leak_rate
        self.bucket = deque()
        self.last_leak = time.time()
    
    def allow_req(self):
        now = time.time()

        leak_time = now - self.last_leak
        leaked = int(leak_time * self.leak_rate)
        if leaked > 0:

            # Remove leaked requests
            for _ in range(min(leaked, len(self.bucket))):
                self.bucket.popleft()
            self.last_leak = now


        # check if there's capacity and add the new reqquest
        if len(self.bucket) < self.capacity:
            self.bucket.append(now)
            return True
        return False

if __name__ == "__main__":
    limiter = LeakyBucket(5, 1) # 5 requets, 1 leak per second

    for _ in range(10):
        print(limiter.allow_req())
        time.sleep(0.1)

    time.sleep(1)
    print(limiter.allow_req())