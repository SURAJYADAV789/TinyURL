import string

BASE62 = string.digits + string.ascii_letters
BASE = len(BASE62)

def encode_base62(num: int) -> str:
    if num == 0:
        return BASE62[0]
    
    chars = []
    while num:
        num, rem = divmod(num, BASE)
        chars.append(BASE62[rem])
        return ''.join(reversed(chars))