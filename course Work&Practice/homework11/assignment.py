# (Python List)
# copy(), sort(), extend(), join(), reversed()



# example1 of sort()
list_of_fruits=['banana','mango','guava','pineapple','orange']

print(list_of_fruits)

print('-----------------------------------------')

list_of_fruits.sort()

print('New list of fruits--',list_of_fruits)

print('-----------------------------------------')

# example2 of sort()
list2=['b', 'c','d','a', 'f', 'g', 't', 'r', 'e','h',]
print(list2)
print('-----------------------------------------')
list2.sort()

print('new arenged list2---',list2)
print('-----------------------------------------')
# example3 of sort()
list3=[20,80,22,100,50]
print(list3)

print('-----------------------------------------')

list3.sort()

print('new sorted list3--',list3)
print('-----------------------------------------')

# example1 of copy()
list_of_num=[10,20,30,40]
print(list_of_num)
num_list=list_of_num.copy()
print("num_ list--",num_list)
print('-----------------------------------------')

# example2 of copy()
m_list=['Rahim','Karim','Fahad','Rahman','Tamim']
print('m_list--',m_list)

n_list=m_list.copy()

print('-----------------------------------------')

# example3 of copy()
roll_num=[715006,715008,716020,602210,602301]
print(roll_num)
std_num=roll_num.copy()
print('Number of students--',std_num)

# example1 of extend()
num1=[1,2,3,4,5,6]
num2=[7,8,9]
print(num1)
num1.extend(num2)
print('Extended num--',num1)
print('-----------------------------------------')
# example2 of extend()
name1=['Rahim','Karim','Fahad','Rahman','Tamim']
print(name1)
name1.extend(['Tahmid','Jibon'])
print('Extended name list---',name1)
print('-----------------------------------------')

# example3 of extend()
city=['Chapainawabganj','Rajshahi','Dhaka','Rangpur']
print(city)
city.extend(['Shylet','Chottogram'])
print('Extended list of cities--',city)
print('-----------------------------------------')

# example1 of reverse()
li1=['banana','mango','guava','pineapple','orange']
print(li1)
li1.reverse()
print('li1 reverse--',li1)
print('-----------------------------------------')


li2=[10,20,30,40,50,60,70,80,90,100]
print(li2)
li2.reverse()
print("li2 reverse--",li2)
print('-----------------------------------------')

# example3 of reverse()
li3=['Chapainawabganj','Rajshahi','Dhaka','Rangpur']
print(li3)
li3.reverse()
print('li3 reversed',li3)
print('-----------------------------------------')

# example1 of join()
n1=['C','h','a','p','a','i','n','a','w','a','b','g','a','n','j']
print(''.join(n1))

# example2 of join()
n2=['a','b','c','d','e','f','g','h']
print('-'.join(n2))
print('-----------------------------------------')

# example3 of join()
n3=['10','20','30','40']
j='%'
print(j.join(n3))
print('-----------------------------------------')

