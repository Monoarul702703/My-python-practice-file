a=int(input('input value of a='))
b=int(input('input value of b='))
c=int(input('input value of c='))


if (a<b)and(a<c):
    print('Smallest Number a=',a)
if (b<c)and(b<a):
    print('Smallest Number b=',b)
if(c<a)and(c<b):
    print('Smallest Number c=', c)
else:
    print('Smallest Number c=',c)