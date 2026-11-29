precedence = {
    '+': 1,
    '-': 1,
    '*': 2,
    '/': 2
}

s = input("Enter expression: ")
operators = []
operands = []
valid = True
need_operand = True

def reduce():
    op = operators.pop()
    b = operands.pop()
    a = operands.pop()

    operands.append("(" + a + op + b + ")")

for ch in s:
    if ch.isalnum() and need_operand:
        operands.append(ch)
        need_operand = False

    elif ch in precedence and not need_operand:
        while (operators and
               precedence[operators[-1]] >= precedence[ch]):
            reduce()

        operators.append(ch)
        need_operand = True

    else:
        valid = False
        break

if valid and not need_operand:
    while operators:
        reduce()

    print("Parsed Expression:", operands[0])
    print("String Accepted")

else:
    print("String Rejected")