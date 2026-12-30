def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)
n=int(input("enter a number: "))
if(n>=0):
    x=fact(n)
    print("factorial of ",n,"is ",x)
else:
    print("Factorial is not defined for negative numbers")
