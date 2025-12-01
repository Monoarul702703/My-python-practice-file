# Age - based discount ERP logic 
# *( married ( 20%))
# *( Single (5%))
# *( friends (10%) )

age=int(input("Enter your age= "))

status=int(input("Enter your status(Are you married: 1.married 2.friends ?)="))
amount=int(input("Enter Your Total shoping amount= "))


if age>=18 and status=="married":
    print("You will get dicount(20%) and your total payable bill is= ",amount-(amount*0.2))
elif age<=18 and status=="friends":
    print("You will get dicount(10%) and your total payable bill is= ",amount-(amount*0.1))
else:
    print("You will get dicount(5%) and your total payable bill is= ",amount-(amount*0.05))
