import shutil
import time

fps = 30      #Don't make it bigger than 100fps
change_speed = 4
work_time = 10

def get_terminal_size():
    size = shutil.get_terminal_size()
    return size.columns, size.lines

def green_gradient():
    global change_speed, green, direction_back
    if direction_back == False:
        green += change_speed
    else:
        green -= change_speed
    if green >= 254:
        green = 255
        direction_back = True
    if green <= 0:
        green = 0
        direction_back = False    


green = 0
frames = fps * work_time
direction_back = False

print("\x1b[?1049h")
print("\x1b[?25l")
try:
    for i in range (frames + 1):
        green_gradient()
        latency_start = time.perf_counter()
        columns, rows = get_terminal_size()
        print("\x1b[H")
        for j in range (rows - 2):
            step = 255 / (columns - 1)

            blue = 255
            red = 0
            for x in range (columns):
                print(f"\x1b[48;2;{int(red)};{green};{int(blue)}m" + " " + "\x1b[0m", end = "")
                blue -= step
                red += step

        if i == 1:
                start_time = time.perf_counter()
        elif i == (frames - 1):
                end_time = time.perf_counter()
        latency_end = time.perf_counter()
        print(f"Frame: {int(i)}", end = "  ")
        print(f"latency: {latency_end - latency_start}")
        latency = latency_end - latency_start

        time.sleep(max(0, (1 / fps - latency)))
    print("\x1b[?25h")
    print(f"Real FPS: {(frames) / (end_time - start_time)}")

except KeyboardInterrupt:
    print("\nProgram terminated by user.")
    print("\x1b[?25h")