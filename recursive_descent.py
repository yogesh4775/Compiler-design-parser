s = input("Enter expression: ") + "$"
pos = 0

def E():
    return T() and E_prime()

def E_prime():
    global pos

    if s[pos] == '+':
        pos += 1
        return T() and E_prime()

    return True

def T():
    global pos

    if s[pos] == 'i':
        pos += 1
        return True

    return False

if E() and s[pos] == '$':
    print("String Accepted")
else:
    print("String Rejected")