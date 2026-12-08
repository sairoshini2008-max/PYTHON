import math as z
print("1:Equilateral Triangle\n 2:Isosceles Triangle\n3:Scalene Triangle\n4:Right Triangle\n5:Acute Triangle\n")
choice=int(input("enter your choice to calculate area of that triangle: "))
match choice:
   case 1:
       a=int(input("enter side of triangle:"))
       A = (z.sqrt(3/16))*a**2
       print("area of Equilateral Triangle :",A)
      
   case 2:
       b=int(input("enter base of of triangle:"))
       h=int(input("enter height of triangle:"))
       A=0.5*b*h
       print("area of Isosceles Triangle: ",A)
      
   case 3:
       a=int(input("enter side of triangle:"))
       b=int(input("enter side of triangle:"))
       c=int(input("enter side of triangle:"))
       if a+b > c and b+c > a and a+c > b:
           s = (a+b+c)/2
           A = z.sqrt(s*(s-a)*(s-b)*(s-c))
           print("Area of Scalene Triangle:", A)
       else:
           print("Invalid triangle sides")
   case 4:
       b=int(input("enter side of triangle:"))
       a=int(input("enter side of triangle:"))
       A=0.5*b*a
       print("area of Right Triangle: ",A)
   case 5:
       b=int(input("enter base of of triangle:"))
       h=int(input("enter height of triangle:"))
       A=0.5*b*h
       print("area of Acute Triangle: ",A)
   case _:
       print("incorrect choice")
