# @timer decorator (Sun Dec 13, Real Python decorators primer).
# Prints how long the wrapped function took, then returns its result.
# Pattern: decorator template + functools.wraps (keeps __name__),
# time.perf_counter() before and after. Run: uv run timer.py

import functools
import time


def timer(func):
    """Measure the runtime of a given function."""

    @functools.wraps(func)
    def wrapper_timer(*args, **kwargs):
        start_time = time.perf_counter()
        val = func(*args, **kwargs)
        end_time = time.perf_counter()
        runtime = end_time - start_time
        print(f"The runtime of {func.__name__} is {runtime:.4f} secs.")
        return val

    return wrapper_timer


@timer
def slow_func(number_times):
    for _ in range(number_times):
        sum([number**2 for number in range(10_000)])


if __name__ == "__main__":
    slow_func(10)
    print(slow_func.__name__)
