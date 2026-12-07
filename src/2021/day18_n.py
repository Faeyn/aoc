from pathlib import Path

with open(Path(__file__).parent / ".input/day18") as f:  # pyright: ignore[reportCallIssue]
    data = f.read().split()

t1 = "[[[[[9,8],1],2],3],4]"


def explode(s):
    layer = 0
    idx_s = 0
    idx_e = 0
    left_v = 0
    left_v_idx = 0
    right_v = 0
    right_v_idx = 0

    for i, ch in enumerate(s):
        if idx_s == 0 and ch.isdigit():
            left_v = ch
            left_v_idx = i

        if idx_e != 0 and ch.isdigit() and right_v_idx == 0:
            right_v = ch
            right_v_idx = i

        if ch == "[":
            layer += 1

        if ch == "]":
            if layer == 5 and idx_e == 0:
                idx_e = i + 1

            layer -= 1

        if layer == 5 and idx_s == 0:
            idx_s = i

    print(idx_s, idx_e, left_v, left_v_idx, right_v, right_v_idx)
    output = s
    if left_v == 0:
        output = output[:idx_s] + "0" + output[idx_e:]


print("012345678901234567892")
print(t1)
explode(t1)
