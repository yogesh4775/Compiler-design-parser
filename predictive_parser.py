table = {
    ('S', 'a'): 'aSb',
    ('S', 'b'): '',
    ('S', '$'): ''
}

s = input("Enter string: ") + "$"
stack = ['$', 'S']
i = 0

while stack:
    top = stack.pop()
    current = s[i]

    if top == current:
        i += 1

    elif (top, current) in table:
        production = table[(top, current)]
        stack.extend(reversed(production))

    else:
        break

if not stack and i == len(s):
    print("String Accepted")
else:
    print("String Rejected")