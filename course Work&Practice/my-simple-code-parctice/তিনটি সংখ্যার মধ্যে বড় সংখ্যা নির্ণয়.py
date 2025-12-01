#তিনটি সংখ্যার মধ্যে বড় সংখ্যা নির্ণয়
a=int(input('input value of a='))
b=int(input('input value of b='))
c=int(input('input value of c='))


if (a>b)and(a>c):
    print('Largest Number a=',a)
if (b>c)and(b>a):
    print('Largest Number b=',b)

else:
    print('Largest Number c=',c)