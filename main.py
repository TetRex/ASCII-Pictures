import shutil

def get_terminal_size():
    size = shutil.get_terminal_size()
    return size.columns, size.lines

print("\x1b[?1049h")
while True:
    columns, rows = get_terminal_size()
    print("\x1b[H")
    for j in range (rows):
        step = 255 / (columns - 1)

        blue = 255
        red = 0
        for i in range (columns):
            print(f"\x1b[48;2;{int(red)};0;{int(blue)}m" + " " + "\x1b[0m", end = "")
            blue -= step
            red += step