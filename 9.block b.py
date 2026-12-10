for p in range(2, 98):
    found_p = 0
    found_next = 0

    for d in range(2, p):
        if p % d == 0:
            found_p = d
            break

    q = p + 2

    for d in range(2, q):
        if q % d == 0:
            found_next = d
            break

    if found_p == 0 and found_next == 0:
        print(f"({p}, {q})")