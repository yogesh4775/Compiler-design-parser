action = {
    (0, 'c'): 's3', (0, 'd'): 's4',
    (1, '$'): 'acc',
    (2, 'c'): 's3', (2, 'd'): 's4',
    (3, 'c'): 's3', (3, 'd'): 's4',
    (4, 'c'): 'r3', (4, 'd'): 'r3',
    (4, '$'): 'r3',
    (5, '$'): 'r1',
    (6, 'c'): 'r2', (6, 'd'): 'r2',
    (6, '$'): 'r2'
}

goto = {
    (0, 'S'): 1,
    (0, 'C'): 2,
    (2, 'C'): 5,
    (3, 'C'): 6
}

productions = {
    1: ('S', 'CC'),
    2: ('C', 'cC'),
    3: ('C', 'd')
}

s = input("Enter string: ") + "$"
stack = [0]
i = 0

while True:
    state = stack[-1]
    symbol = s[i]

    act = action.get((state, symbol), "")

    if act == "acc":
        print("String Accepted")
        break

    elif act.startswith('s'):
        stack.append(int(act[1:]))
        i += 1

    elif act.startswith('r'):
        lhs, rhs = productions[int(act[1:])]

        for j in range(len(rhs)):
            stack.pop()

        stack.append(goto[(stack[-1], lhs)])

        print("Reduce:", lhs, "->", rhs)

    else:
        print("String Rejected")
        break