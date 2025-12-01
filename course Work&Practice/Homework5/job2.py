# GPA calculator 
mark=int(input("Enter your mark= "))
if mark>=80:
    print("Your grade is=A+(GPA-5.00)")
elif mark>=70:
    print("Your grade is=A (GPA-4.00)")
elif mark>=60:
    print("Your grade is=A-(GPA-4.00)")
elif mark>=50:
    print("Your grade is=B (GPA-4.00)")
elif mark>=40:
    print("Your grade is=C (GPA-4.00)")
elif mark>=33:
    print("Your grade is=D (GPA-4.00)")
else:
    print("Your grade is=F (Fail..)")
