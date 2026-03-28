print("Hello World!")
'''for multiple line comments'''

'''x = 5 #we can not use a number ass first charr in name of variables
y = 'apple' # no spaces between the variable name
z = 3.14 # we can not use - in variable name
a = False
print(x,y,z)'''

a,b,c = 50 ,25,30
x=y=z = 70
#print(a,b,c)
#print(a+b+c)
#print(x,y,z)
#print(type(x))

s =x+y
#print(s)
#print("the addition of x & y = ",x+y)

# string declaration -- we can use '' and also ""
str = 'Hello World'
#print(str[0:5])
#print(str.upper())
#also we can use ''' for multi line 

str2 = ''' this line of code 
         will print hello world '''
#print(str2)

#print(str+" "+str2)

#### Data Types
# 1. list[] , 2. tuples() 3.sets{} , 4.dictionaries
## List 

list1 = ["apple","banana","cherry"]
#print(list1)
#print(list1[0])
#print(list1[0:5])
#print(len(list1))
#print(type(list1))
list1.append("papaya")
# we can use insert for a particular index
list1.insert(0,"papaya")
#print(list1)
#list1.remove("papaya")
#list1.clear()
#list1.sort()
#print(list1)

list2 = [5,6,3,89,0,7,10]
list2.sort()
list2.sort(reverse= True)
#print(list2)
list3 = list2.copy()
list4 = list1+list2
#print(list4)

## Tuples
# Tuple is unchangable and it can not be modified unlike List
# for perrforming any operation we use typecasting

tuple1 = ("apple","banana","cherry")
#print(tuple1) # same operations performed as List
#print(len(tuple1))
t = list(tuple1)
t[1] = "orange"
tuple1 = (tuple(t))

#print(tuple1)

## Sets(unordered)

set1 = {"apple","banana","cherry"}
set2 = {1,2,3}
set3 = set1.union(set2) # for  concatenation
set1.update(set2) # we can also use update
#print(set1)
#print(set3)
#print(set1)
#print("union of two sets",set1 | set2)
#print("intersection of two sets",set1 & set2)

# we can not use index bcz it is unordered
# we use for loop for printing the outputs
#for x in set1:
    #print(x)

## Dictionaries(ordered and changable)

dict1 = {
       "brand": "ford",
       "model": "modeling",
       "year ": 1970
}
d = dict1.keys()
d = dict1.values()
d = dict1.items()
#print(dict1["brand"])
#print(d)
dict1.update({"year": 2026})
dict1.pop("year")
#print(dict1)


'''num = 2

if num==0:
    print(" number is zero")
elif num%2 == 0:
    print("number  is even")
else:
    print(" number is odd")'''

'''i = 1
while i< 11:
    print(i)
    i += 1'''

'''num = 2
for x in range(11):
    print(num * x)'''

'''def add(num1,num2):
    sum  = num1+num2
    return sum
num1 = int(input("enter first number addition:\n"))
num2 = int(input("enter second number addition:\n"))

print(add(num1,num2))'''

'''def greet(name):
    print("hello ,how are youu ",name)

    greet('john')'''

####  How to handle error in code 

'''try:
    print(x)
except Exception as e:
    print(e)'''

'''f = open("data.txt","r")
print(f.read())
#print(f.read(10))
f.close()'''

'''f= open("test.txt","a")
f.write("this is a test creating a new file")
f.close()'''

#import os
#os.remove("test.txt")
#os.remove("data.txt")
## for checking current time
'''import datetime
time = datetime.datetime.now()
print(time)'''


import datetime
from time import sleep


while True:
    time = datetime.datetime.now()
    print(time)
    sleep(2)