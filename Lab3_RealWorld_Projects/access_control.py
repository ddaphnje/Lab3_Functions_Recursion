SEED_NUM = 3
FAVORITE_ARTIST = "PARAMORE"

CONTROL_NUM = max(1, SEED_NUM)


def audit_log(func):
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

def compute_access_level(CONTROL_NUM):

    access_level = CONTROL_NUM * 3 + len(FAVORITE_ARTIST)
    return access_level

@audit_log
def validate_access(level):
    threshold = CONTROL_NUM * 5
    if level >= threshold:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"