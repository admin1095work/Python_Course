import time
from functools import wraps

def cache_result(func):
    journal = {}
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not (args, tuple(sorted(kwargs.items()))) in journal:
            journal[(args, tuple(sorted(kwargs.items())))] = func(*args, **kwargs)
        return journal[(args, tuple(sorted(kwargs.items())))]
    return wrapper

def retry(max_attempts: int = 3, delay: float = 0.1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for n in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except ConnectionError:
                    if n == max_attempts - 1:
                        raise
                    time.sleep(delay)
            return None
        return wrapper
    return decorator

attempt_counter = 0

@cache_result
@retry(max_attempts=3, delay=0.1)
def get_user_profile(user_id: int, include_roles: bool = False) -> dict:
    global attempt_counter
    attempt_counter += 1
    if attempt_counter < 3:
        raise ConnectionError("Временный сбой БД")
    return {"id": user_id, "roles": ["admin"] if include_roles else []}


def main():
    print(get_user_profile(user_id=42, include_roles=True))


if __name__ == '__main__':
    main()

