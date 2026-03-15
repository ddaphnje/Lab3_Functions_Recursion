base_case = 0

# 2.
def audit_log(func):
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

def _inner_shutdown(power):
    print(f"Signal Strength: {power}")
    if power == base_case:
        return 0
    return 1 + _inner_shutdown(power - 1)

@audit_log
def signal_shutdown(power):

    return _inner_shutdown(power)




# 3. 

def play_count_stream(limit):
    for i in range(limit):
        if i % 2 == 0:
            yield i**2


def monitor(func):
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = func(*args, **kwargs)
        print("Processing Completed")
        return result
    return wrapper

@monitor
def stream(limit):
    total_plays = 0
    records = 0
    for play in play_count_stream(limit):
        print(f"  Play count: {play}")
        total_plays += play
        records += 1
    return total_plays, records