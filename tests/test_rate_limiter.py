import unittest

from fastapi import HTTPException

from app.rate_limiter import RateLimiter


class TestRateLimiter(unittest.TestCase):

    def setUp(self):

        self.now = 0

        self.limiter = RateLimiter(
            max_per_minute=2,
            max_per_day=5,
            clock=lambda: self.now
        )

    def test_requests_within_limit(self):

        self.limiter.check()
        self.limiter.check()

        self.assertEqual(
            len(self.limiter.requests),
            2
        )

    def test_minute_limit_exceeded(self):

        self.limiter.check()
        self.limiter.check()

        with self.assertRaises(
            HTTPException
        ) as context:

            self.limiter.check()

        self.assertEqual(
            context.exception.status_code,
            429
        )

    def test_minute_limit_reset(self):

        self.limiter.check()
        self.limiter.check()

        self.now += 61

        self.limiter.check()

        self.assertEqual(
            len(self.limiter.requests),
            3
        )

    def test_daily_limit_exceeded(self):

        for _ in range(5):

            self.limiter.check()

            self.now += 61

        with self.assertRaises(
            HTTPException
        ) as context:

            self.limiter.check()

        self.assertEqual(
            context.exception.status_code,
            429
        )

    def test_daily_limit_reset(self):

        for _ in range(5):

            self.limiter.check()

            self.now += 61

        self.now += 86400

        self.limiter.check()

        self.assertEqual(
            len(self.limiter.requests),
            1
        )


if __name__ == "__main__":
    unittest.main()