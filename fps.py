import time

fps = 30
frames = 500 + 1

for i in range(frames):
    latency_start = time.perf_counter()
    print("\x1b[2J")
    print("\x1b[H")
    print(f"Frame: {i}")
    if i == 1:
        start_time = time.perf_counter()
    elif i == (frames - 1):
        end_time = time.perf_counter()
    latency_end = time.perf_counter()
    print(f"latency: {latency_end - latency_start}")
    latency = latency_end - latency_start
    time.sleep(1 / fps - latency)


print(f"Real FPS: {(frames - 2) / (end_time - start_time)}")

