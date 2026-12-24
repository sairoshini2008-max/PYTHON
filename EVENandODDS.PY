n=int(input(" enter no of numbers : "))
even,odd =0,0
for i in range(n):
    x= int(input(" enter number : "))

    if x%2==0:
        even+=1
    else:
        odd+=1
print("no of evens in this n numbers :",even," no of odds in n numbers :",odd)
