from django.core.cache import cache


RATE_LIMIT = 10   # requests
WINDOW = 30       # seconds


def is_rate_limited(ip):
    key = f'rate:{ip}'
    count = cache.get(key,0)

    if count >= RATE_LIMIT:
        return True
    

    if count == 0:
        cache.set(key, 1, WINDOW)
    else:
        cache.incr(key)

    return False    