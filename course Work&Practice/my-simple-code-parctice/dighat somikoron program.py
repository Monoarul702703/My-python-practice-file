#Example of dighat somikoron-->4x**2-5x-12,3x**2-5x+2
#callin the math inport function
import math


# input the value of somikoron
a=int(input('Enter the value of a='))
b=int(input('Enter the value of b='))
c=int(input('Enter the value of c='))

#Nischayok er sutro
D=((b**2)-(4*a*c))
#ekhon dighat somikoron nir-noy er sutro poyog korlam (function) soho kare
if D>0:
    x=(-b/(2*a))
    print("The value of x is= ",x)


elif D==0:
    X1=(-b+math.sqrt(D))/(2*a)
    X2=(-b-math.sqrt(D))/(2*a)
    print("X1=",X1) #output code
    print("X2=",X2) #output code

else:
    print("Roots are imaginary") #jodi kono sortoi sotto na hoy tahole eta print hove
