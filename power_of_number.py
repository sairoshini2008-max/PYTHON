base = int(input("Enter base value: "))
exp = int(input("Enter exponent value: "))
r = 1
if exp > 0:
    for i in range(exp):
        r = r * base
elif exp < 0:
    for i in range(-exp):
        r = r * base
    r = 1 / r
print("Base", base, "with exponent", exp, "result:", r)
