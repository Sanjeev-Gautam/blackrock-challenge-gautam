import time
import psutil
import threading


start_time = time.time()


def get_performance():
    elapsed = time.time() - start_time
    memory = psutil.Process().memory_info().rss / 1024 / 1024
    threads = threading.active_count()

    return {
        "time": f"{elapsed:.3f} seconds",
        "memory": f"{memory:.2f} MB",
        "threads": threads
    }