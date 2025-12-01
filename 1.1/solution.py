import sys

pos = 50
password = 0
size = 100

for inst in sys.stdin:
    dir = inst[0].lower()
    offset = int(inst[1:])
    match dir:
        case 'r':
            pos = (pos + offset) % size
        case 'l':
            pos = (pos - offset) % size
    if pos == 0:
        password += 1

print(password)