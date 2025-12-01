
text="the quick brown fox Jumps over the lazy Dog"


print('1-',text.lower())
print("----------------------------------------")

print('2-',text.upper())
print("----------------------------------------")

print('3-',text.title())
print("----------------------------------------")

print('4-',text.swapcase())
print("----------------------------------------")

print('5-',text.capitalize())
print("----------------------------------------")

print('6-',text.casefold())
print("----------------------------------------")

print('7-',text.expandtabs(tabsize=8))
new_text=text.replace("fox","dog")
print("----------------------------------------")

print('8-',new_text)
print("----------------------------------------")

print('9-',text.split(', '))
print("----------------------------------------")

spaces="    He is driving the car  "
print('10-',spaces.strip())
print("----------------------------------------")

print('11-',spaces.rstrip())
print("----------------------------------------")

print('12-',spaces.lstrip())

      
