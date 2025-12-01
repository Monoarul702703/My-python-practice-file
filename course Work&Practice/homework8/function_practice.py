
# 1. Write 5 different functions and show us various use in your program. (Real life problem)


def greet():
    g="'Monoarul'"
    print("As-salamualikumn ",g)
greet()

print("-----------------------------------------------")

def add(num1,num2):
    add=num1+num2
    
    return add
sumation=add(88,40)
print("The addition result is= ",sumation)
print("-----------------------------------------------")

def square(num1):
    square=num1**2

    return square
power_2=square(5)
print("The square of number-5 is= ",power_2)
print("-----------------------------------------------")

def triangle_area(a,b,c):
    '''solving area of a three arms triangle useing function'''
    s=((a+b+c)/2)
    triangle_area=((s*((s-a)*(s-b)*(s-c)))**0.5)

    return triangle_area
# area=triangle_area(5,8,12)
a=int(input('Enter the 1st number='))
b=int(input('Enter the 2st number='))
c=int(input('Enter the 3st number='))
area=triangle_area(a,b,c)
print("The triangle area is= ",area)
print("-----------------------------------------------")

def multiplication(a,b,c=50):
    '''multiplication of three numbers with a default value'''
    multiplication=a*b*c
    return multiplication
multi=multiplication(5,2)
print("The multiplication of 3 numbers is= ",multi)

print("-----------------------------------------------")

