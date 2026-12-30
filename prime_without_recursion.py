n=int(input("enter a number: "))
fac=0
if n>0:
    for i in range(1,n//2+1):
        if n%i==0:
            fac+=1
        if fac>1:
            break
if fac==1:
    print(n,"is a prime number")
else:
    print(n,"is not prime")
