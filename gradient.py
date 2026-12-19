import shutil
import time

def get_terminal_size():
    size = shutil.get_terminal_size()
    return size.columns, size.lines

fps = 30
frames = 500 + 1

print("\x1b[?1049h")
for i in range (frames):
    latency_start = time.perf_counter()
    columns, rows = get_terminal_size()
    print("\x1b[H")
    print(f"Frame: {i}")
    for j in range (rows):
        step = 255 / (columns - 1)

        blue = 255
        red = 0
        for x in range (columns):
            print(f"\x1b[48;2;{int(red)};0;{int(blue)}m" + " " + "\x1b[0m", end = "")
            blue -= step
            red += step

    if i == 1:
            start_time = time.perf_counter()
    elif i == (frames - 1):
            end_time = time.perf_counter()
    latency_end = time.perf_counter()
    print(f"latency: {latency_end - latency_start}")
    latency = latency_end - latency_start

    time.sleep(1 / fps - latency)


print(f"Real FPS: {(frames - 2) / (end_time - start_time)}")
