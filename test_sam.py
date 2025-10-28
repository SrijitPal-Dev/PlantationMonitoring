# test_sam.py
import time
print("[TEST_SAM] start")
start = time.time()
# import inside try to show where it blocks
try:
    from utils import sam_helper
    print("[TEST_SAM] imported sam_helper")
    # call only the very light function to check device detection
    dev = sam_helper.get_device()
    print(f"[TEST_SAM] get_device -> {dev}")
    # do NOT load full model yet; try just import and device check
except Exception as e:
    print("[TEST_SAM] exception:", e)
print("[TEST_SAM] done (elapsed {:.2f}s)".format(time.time()-start))
