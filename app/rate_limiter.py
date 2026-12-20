import os
import time
import math

from collections import deque
from threading import Lock

from dotenv import load_dotenv
from fastapi import HTTPException

load_dotenv()


class RateLimiter:

    def __init__(
        self,
        max_per_minute=5,
        max_per_day=25,
        clock=time.monotonic
    ):

        if max_per_minute < 1 or max_per_day < 1:
            raise ValueError(
                "Rate limits must be positive."
            )

        self.max_per_minute = max_per_minute
        self.max_per_day = max_per_day

        self.clock = clock

        self.requests = deque()

        self.lock = Lock()

    def check(self):

        with self.lock:

            now = self.clock()

            # Remove requests older than 24 hours

            while (
                self.requests
                and now - self.requests[0] >= 86400
            ):

                self.requests.popleft()

            # Requests within the last minute

            recent_requests = [
                timestamp
                for timestamp in self.requests
                if now - timestamp < 60
            ]

            retry_after = 0

            # Check daily limit

            if len(self.requests) >= self.max_per_day:

                retry_after = max(
                    retry_after,
                    self.requests[0] + 86400 - now
                )

            # Check minute limit

            if len(recent_requests) >= self.max_per_minute:

                retry_after = max(
                    retry_after,
                    recent_requests[0] + 60 - now
                )

            # Reject excessive requests

            if retry_after > 0:

                raise HTTPException(
                    status_code=429,
                    detail=(
                        "AI usage limit reached. "
                        "Please try again later."
                    ),
                    headers={
                        "Retry-After": str(
                            math.ceil(retry_after)
                        )
                    }
                )

            # Register accepted request

            self.requests.append(now)


ai_rate_limiter = RateLimiter(
    max_per_minute=int(
        os.getenv("AI_REQUESTS_PER_MINUTE", "5")
    ),
    max_per_day=int(
        os.getenv("AI_REQUESTS_PER_DAY", "25")
    )
)


def check_ai_rate_limit():

    ai_rate_limiter.check()