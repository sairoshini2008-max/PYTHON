n= int(input("enter how many numbers :"))
NUMBERS= []
for i in range(n):
    x = int(input("enter a number :"))
    NUMBERS.append(x)

minimum=min(NUMBERS)
maximum=max(NUMBERS)
print("MINIMUM NUMBER : ",minimum)
print("MAXIMUM NUMBER : ",maximum)
