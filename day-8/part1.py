with open("input.txt") as f:
    lines = [line.strip().split(":")[-1].strip() for line in f]

seed = lines[0]
start = int(lines[1])
length = int(lines[2])

password = seed

n = 1
while len(password) < start + length:
    copy = password[n - 1 : 2 * n - 1]
    password += copy[::-1]
    n += 1

print(password[start - 1 : start + length - 1])
