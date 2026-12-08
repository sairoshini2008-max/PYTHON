p =int(input("the amount u require : "))
r=float(input("how much rate u need to require:  "))
t=int(input("duration for interest:   "))

print("the amount u taken for interest is ",p,"with interest rate ",r,"you should return amount in time ",t,"years")
simple_interest=(p*t*r)/100
print("your interest :",simple_interest)
