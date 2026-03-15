# main.py
from access_control import *
from media_engine import *


access_level = compute_access_level(CONTROL_NUM)

decision = validate_access(access_level)

# 1. 
print(f"CONTROL_NUM Used: {CONTROL_NUM}")
print(f"FAVORITE_ARTIST Length: {len(FAVORITE_ARTIST)}")
print(f"Computed Access Level: {access_level}")
print(f"Threshold Applied: {CONTROL_NUM * 5}")
print(f"Final Authorization Decision: {decision}")


# 2.
power = CONTROL_NUM + len(FAVORITE_ARTIST)
total_calls = signal_shutdown(power)


print("\n--- Assessment Data ---")
print(f"CONTROL_NUM Used        : {CONTROL_NUM}")
print(f"Initial Signal Strength : {power}")
print(f"Base Case Condition     : {base_case}")
print(f"Total Recursive Calls   : {total_calls}")

# 3.
stream_limit = CONTROL_NUM + len(FAVORITE_ARTIST)
total_plays, records_processed = stream(stream_limit)

print("\n--- Assessment Data ---")
print(f"CONTROL_NUM Used        : {CONTROL_NUM}")
print(f"FAVORITE_ARTIST Used    : {FAVORITE_ARTIST}")
print(f"Computed Stream Limit   : {stream_limit}")
print(f"Total Plays             : {total_plays}")
print(f"Number of Records       : {records_processed}")