# write a program to input 2 numbers and pritn their sum

num1=int(input("enter first number:"))
num2= int(input("enter your second number:"))
print("the sum of num1 and num2 is:", num1+num2)

# wap to input side of a square and print its area

side=float(input("enter a side of a square:"))
print(" the area of a square is :", side*side)

# wap to input 2 floatng number and print their average

float1=float(input("enter first float number:"))
float2= float(input("enter your second float number:"))
average= (float1+float2)/2
print (" the average of 2 float numbers is:", average)


"""wap to input 2 int numbers , a and b
print true if a is greater than or equal to b. if not print false."""

a= int(input("enter integer 1:"))
b=int(input("enter integer 2:"))
if a>=b:
    print("true")
else:
    print("false")