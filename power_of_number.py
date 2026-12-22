base= int(input("enter base value : "))
exp= int(input("enter exponent value : "))
r=1
for i in range(0,exp+1):
    r=r*base
print("base",base,"with exponent ",exp,"result : ",r)
