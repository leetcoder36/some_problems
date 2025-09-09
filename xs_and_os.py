def xs_and_os(input: str):
    x_count = 0
    o_count = 0
    for char in input:
        if char == 'x':
            x_count += 1
            continue
        if char == 'o':
            o_count += 1
            continue

    return x_count == o_count


print(xs_and_os("xo"))
