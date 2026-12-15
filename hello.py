import numpy as n
a=n.array([1,2,3])
print(a)
print("type of a is: ",type(a))
print("dimensions of array : ",a.ndim )

x=n.array([[10,20,30],[1,2,3],[4,5,6]])
print("two dimensional array : " ,x)
print("type of x is: ",type(x))
print("dimensions of array : ",x.ndim )

print(n.array([1,2,3]))
print(n.array([1,2,3],dtype=float))
print(n.array([1,2,3],dtype=complex))
print(n.array([1,2,3],dtype=str))
print(n.array([1,2,3],dtype=bool))
print(n.array([1,2,3],dtype=object))

b=n.zeros(10)
print(b)

c=n.ones(10)
print(c)

w=n.arange(1,22,2)
print(w)
y=n.arange(10)
print(y)
z=n.arange(5,10)
print(x)

e=n.linspace(1,22,5)
print(e)

f=n.full(6,55)
print(f)

j = n.array([1,2,3,4,5,6,7])
print("sequcence values using slicing: ",j[0:3])

print("specific values using slicing  : ",j[::2])

print("addition of 1D array :",j+5)

k=n.array([1,65,55,85,74,11,111,20,2,6])
print(" original array:", k)
L= n.sort(k)
print("after array is sorted : ",L)
print(L[1::])
print(L[::1])
print(L[2::])
print(L[::2])

m = n.array([11,22,33,55,44,66])
result =m*333
print(result)

o=n.array([[11,22],[5,4]])
p=n.array([9,8])
print(" array 1: ",o,"\n array 2: ",p)
print("dimensions of array 1: ",o.ndim,"\n array2 : " ,p.ndim)
print("shape of array 1: ",o.shape,"\n array2 : ",p.shape)
print("size of array1 : ",o.size,"\n array 2 : ",p.size)
print("multiplication : ",o*p)
print("multiplication : ",o@p)
print("transpose of array 1 : ",o.T)
print("transpose of array 2 : ",p.T)
