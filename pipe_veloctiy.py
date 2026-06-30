pd1=float(input("Enter the pipe diameter in m: "))
pd2=float(input("Enter the second pipe diameter in m: "))
pd3=float(input("Enter the third pipe diameter in m: "))
a1=3.14159*(pd1/2)**2
a2=3.14159*(pd2/2)**2
a3=3.14159*(pd3/2)**2
v1=float(input("Enter the velocity in the first pipe in m/s: "))
v2=float(input("Enter the velocity in the second pipe in m/s: "))
v3=((a1*v1)+(a2*v2))/a3
print("The velocity in the third pipe is: ", v3, "m/s")