s = input("Enter string: ")
pos = 0

def match(ch):
    global pos

    if pos < len(s) and s[pos] == ch:
        pos += 1
        return True

    return False

def S():
    global pos

    start = pos

    if match('a') and match('b'):
        return True

    pos = start

    if match('a') and match('c'):
        return True

    pos = start
    return False

if S() and pos == len(s):
    print("String Accepted")
else:
    print("String Rejected")