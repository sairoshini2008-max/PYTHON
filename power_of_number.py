base = int(input("Enter base value: "))
exp = int(input("Enter exponent value: "))
r = 1
if exp > 0:
    for i in range(exp):
        r = r * base

print("Base", base, "with exponent", exp, "result:", r)
