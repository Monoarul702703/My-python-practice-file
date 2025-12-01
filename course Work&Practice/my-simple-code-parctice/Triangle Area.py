a=int(input('input value of a='))
b=int(input('input value of b='))
c=int(input('input value of c='))

if(a+b)>c and (b+c)>a and (c+a)>b:
    S=a+b+c
    Area=(S*(S-a)*(S-b)*(S-c))**0.5
    print(Area)
else:
    print('Triangle is not possible!')