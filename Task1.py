''' Q1 :- Print the given strings as per stated format.

**Given strings**:

"Teknowell" "Edutech" "Chinchwad" 

**Output**:

Teknowell-Edutech-Chinchwad

Concept- [Seperator and End] '''

#print("Teknowell", "Edutech", "Chinchwad" , sep="-")

#print("Rajesh", "Rohit", "Ashish", sep="-", end="-")
#print("R", "R", "A", sep="-")

'''Q2:- Write a program that will convert celsius value to fahrenheit.'''

# celcius = int(input("Enter the the Temperature(celcius):"))
# fahrenheit = (9/5)*celcius + 32
# print("Temperature in fahrenheit:", fahrenheit)

'''Q3:- Take 2 numbers as input from the user.Write a program to swap the numbers without using any special python syntax.'''

# a = int(input("Enter the number a :"))
# b = int(input("Enter the number b :"))
# print("Before swap")
# print("a = ", a)
# print("b = ", b)
# print("After swaping ")
# b=a+b
# a=b-a
# b=b-a
# print(f"a={a}")
# print(f"b={b}")
''' 
a=10, b=20
b= 10+20=30
a=b-a =30-10=20
b=b-a

a = int(input("Enter the number a :"))
b = int(input("Enter the number b :"))
print("Before swap")
print("a = ", a)  10
print("b = ", b)  20
print("After swaping)
tem= a  10
a=b  20
b=temp
print(f"a={a}")
print(f"b={b}")


a = int(input("Enter the number a :"))
b = int(input("Enter the number b :"))
print("before swaping")
print(a)
print(b)
b,a =(a,b)
print("swaping")
print(a)
print(b)
'''

'''Q4:- Write a program to find the euclidean distance between two coordinates.Take both the coordinates from the user as input.'''

# import math
# x1,y1, x2, y2 =(int(input("x1:")), int(input("Y1:")), int(input("x2:")), int(input("Y2:")))
# print(f"x1,y1={x1, y1}")
# print(f"x2, y2={x2, y2}")
# distance = math.sqrt((x2-x1)**2+(y2-y1)**2) 
# print("distance :", distance)

'''Q5:- Write a program to find the simple interest when the value of principle,rate of interest and time period is provided by the user.'''

# P, R, T = (int(input("Principle:")),
#            int(input("Rate of interest:")),
#            int(input("Time Period:")))

# simple_intrest = (P*R*T)/100
# print(f"simple_intrest:{simple_intrest}")


'''Q6:- Write a program that will tell the number of dogs and chicken are there when the user will provide the value of total heads and legs.

For example:
Input:
heads -> 4
legs -> 12
<br>
Output:
dogs -> 2
chicken -> 2
'''
# heads, legs = int(input("Heads: ")), int(input("Legs: "))
# dogs = (legs - 2 * heads) // 2
# chickens = heads - dogs
# if dogs >= 0 and chickens >= 0 and (4 * dogs + 2 * chickens == legs):
#     print(f"Dogs = {dogs}")
#     print(f"Chickens = {chickens}")
# else:
#     print("Invalid input")

'''Q7:- Write a program to find the sum of squares of first n natural numbers where n will be provided by the user.'''

# n=int(input("Enter the numbers:"))
# sum=0
# for i in range (n+1):
#     sum+=i
# print("Addition is :", sum)

'''Q8:- Given the first 2 terms of an Arithmetic Series. Find the Nth term of the series. Assume all inputs are provided by the user.'''

# t1,t2, n= int(input("t1:")), int(input("t2:")), int(input("n:"))

# a, d = (t1, t2-t1)
# nth= a+(n-1)*d
# print(f"Nth term is:{nth}")

'''Q9:- Given 2 fractions, find the sum of those 2 fractions.Take the numerator and denominator values of the fractions from the user.'''

# num1=int(input("Enter the numerator1:"))
# dem1=int(input("Enter the denominator1"))
# num2=int(input("Enter the num2:"))
# dem2=int(input("Enter the denominator2:"))

# upper_cal= num1*dem2 + num2*dem1
# lower_cal= dem1*dem2
# print("Sum of the fraction:", upper_cal/lower_cal)

"""Q10:- Given the height, width and breadth of a milk tank, you have to find out how many glasses of milk can be obtained? Assume all the inputs are provided by the user.


Input:<br>
Dimensions of the milk tank<br>
H = 20cm, L = 20cm, B = 20cm
<br><br>
Dimensions of the glass<br>
h = 3cm, r = 1cm


"""

H, W, B, h , r = int(input("H:")), int(input("W:")), int(input("B:")), int(input("h:")), int(input("r:"))

height = float(input("Enter height of tank: "))
width = float(input("Enter width of tank: "))
breadth = float(input("Enter breadth of tank: "))
glass_capacity = float(input("Enter capacity of one glass: "))
tank_volume = height * width * breadth
glasses = tank_volume // glass_capacity
print("Tank Volume =", tank_volume)
print("Number of glasses =", int(glasses))


