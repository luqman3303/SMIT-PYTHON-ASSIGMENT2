#//........Problem 1: Find the Largest Number..............//
print("Assignment by m.Luqman Ali")
P1=[22,333,444,222,111,555,666,777,888,999]
max_number=max(P1)
print(max_number)

# //........Problem 2: Count Even and Odd Numbers..............//
print("Assignment by m.Luqman Ali")
eve_odd=[11,22,33,44,55,66,77,88,99,101,102,103,104,105,106,107,108,109,110]
for i in eve_odd:
    if i%2==0:
        print(i,"is even")
    else:
        print(i,"is odd")

print("Assignment by m.Luqman Ali")
# //........Problem 3: Search for an Element..............//
S_name=["maan","anas","zampa","luqman","ali","zain","sarah","haseeb"]
Find=input("Enter Name to search")
if Find in S_name:
    print(Find,"is found in the list")
else:
    print(Find,"is not found in the list")

print("Assignment by m.Luqman Ali")
# //........Problem 4: Search for an Element..............//
dupli=[11,22,33,44,55,66,77,66,55,11,44,765,245,865,34,87,39]
unique=[]
for i in dupli:
    if i not in unique:
        unique.append(i)
print(unique)

print("Assignment by m.Luqman Ali")
# //........Problem 6: Student Record Using Dictionary..............//
from multiprocessing import Value
from re import A
from webbrowser import get

data={
    "maan": 55,
    "zampa": 66,
    "anas":77,
    "ali": 88,
    "zain": 99,
    "sarah": 100,
    "haseeb": 101,
    }
get_details=input("Enter Name to get details")
if get_details in data:
     print(data[get_details])
else:
    print("Name not found")

print("Assignment by m.Luqman Ali")
# //........Problem 7:Count Word Frequency..............//
word=["luqman","ali","zain","zampa","maan","anas","haseeb","sarah","ali","zain","zampa","maan","anas","haseeb","sarah"]
frequency={}
for i in word:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
print(frequency)

print("Assignment by m.Luqman Ali")
# //........Problem 8:  Product Price Lookup..............//
products={
    "apple": 100,
    "banana": 200,
    "cherry": 300,
    "date": 400,
    "elderberry": 500,
    }
get_product=input("Enter Product to get price")
if get_product in products:
    print(products[get_product])
else:
    print("Product not found")
print("Assignment by m.Luqman Ali")
# //........Problem 9:  Grade Counter..............//
grades=["A","B","C","D","E","F","A+","B+","C+","D+","E+","F+","A","B","C"]
grade_count={}
for i in grades:
    if i in grade_count:
        grade_count[i]+=1
    else:
        grade_count[i]=1
print(grade_count)
print("Assignment by m.Luqman Ali")
#  //........Problem 10:  Inventory Management..............//
stock={
    "apple": 44,
    "banana": 55,
    "lays"   : 3,
    "juice" : 11
    }
item=input("enter item")
quantity=int(input("enter quantity"))
if item in stock:
    if quantity <= stock[item]:
        stock[item] -= quantity
        print(f"Item Issued Successfully : {stock[item]}")
    else:
        print(f"we have only: {stock[item]} {item}")
else:
    print("invalid item")
print(f"Updated Stock :{stock}")
 