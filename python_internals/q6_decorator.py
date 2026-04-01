# Q6: Decorator with arguments - Retry decorator
import time

def retry(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print("Retrying due to", e)
                    time.sleep(1)
        return wrapper
    return decorator

@retry(3)
def test():
    print("Trying")
    raise Exception("Fail")