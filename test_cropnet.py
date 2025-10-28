# test_cropnet.py
import time
print("[TEST_CROP] start")
start = time.time()
try:
    from utils import cropnet_helper
    print("[TEST_CROP] imported cropnet_helper")
    # instantiate wrapper but do not call .load() yet
    cw = cropnet_helper.CropNetWrapper("models/cropnet_tomato_disease.tflite")
    print("[TEST_CROP] CropNetWrapper created")
except Exception as e:
    print("[TEST_CROP] exception:", e)
print("[TEST_CROP] done (elapsed {:.2f}s)".format(time.time()-start))
