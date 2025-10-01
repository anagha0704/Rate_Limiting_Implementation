import time

class TokenBucket:

    def __init__(self, capacity, fill_rate):
        self.capacity = capacity        # maximum number of tokens a bucket can hold
        self.fill_rate = fill_rate      # Rate at which tokens are added(tokens/second)
        self.tokens = capacity          # Current token count; starting with max tokens(capacity)
        self.last_time = time.time()    # Last time we checked the token count

    def allow_req(self, tokens=1):
        now = time.time()

        time_passed = now - self.last_time
        self.tokens = min(self.capacity, self.tokens + time_passed * self.fill_rate)  # either tokens filled with fill rate*time or if greater than capacity, then capacity
        self.last_time = now

        # if we have enough tokens(we only need 1; so default is 1)
        if self.tokens >= tokens:
            self.tokens -= tokens
            return True
        return False

if __name__ == "__main__":
    limiter = TokenBucket(10, 1) # 10 tokens, fill rate = 1 token per second

    for _ in range(15):
        print(limiter.allow_req())
        time.sleep(0.1)
    
    time.sleep(5)
    print(limiter.allow_req())