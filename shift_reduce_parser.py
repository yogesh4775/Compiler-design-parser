s = input("Enter string: ")
stack = ""

print("Stack\tInput\tAction")

for i in range(len(s)):
    stack += s[i]

    print(stack, s[i+1:], "Shift", sep="\t")

    while True:
        if stack.endswith("ab"):
            stack = stack[:-2] + "S"

        elif stack.endswith("aSb"):
            stack = stack[:-3] + "S"

        else:
            break

        print(stack, s[i+1:], "Reduce", sep="\t")

if stack == "S":
    print("String Accepted")
else:
    print("String Rejected")