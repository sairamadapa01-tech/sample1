#name = "Python"       # string
#age = 22              # int
#height = 5.8          # float
#is_student = True     # boolean

'''print(name,type(name))
print(age, type(age))
print(height, type(height))
print(is_student, type(is_student))'''


'''current_year = int(input("enter a number"))
death_year = 2025
age = current_year - death_year
print("age :",age)'''

'''n = int(input("eneter a number "))
cube = n**3
squar = n**2
print("cube",cube)
print("squar",squar)'''

'''length = int(input("eneter a number"))
width = float(input("eneter a number"))
area = (length*width)
perimeter = 2*(length+width)
print("area :",area)
print("perimeter",perimeter)'''


'''n1 = 2
n2 = 3
print(f"{n1} raised to thr power{n2} is {n1**n2}"  )'''

'''n = float(input("eneter a celuses"))
fahrenheit = (n*9/5)+32
print("fahreheit",fahrenheit)'''

'''A=3
B=7
print("sum of two",A+B)'''

'''n = float(input("eneter a radius "))
radius = 3.1416*n**2
print("radius ",radius)'''
'''a = 3
b=9
a,b=b,a
print(a ,b)'''

'''principal = float(input("eneter a principal"))
rate_of_interset = float(input("eneter a rate of interset"))
time = float(input("eneter a time in a years"))
simple_interset = (principal*rate_of_interset*time)/100
print("simple interset ",simple_interset)'''
'''
n=int(input("eneter a number "))
if n >0:
    print("postive ",n)
elif n < 0:
    print("negative ",n)
else:
    print("zeroo ",n)'''
'''a =5
b = 2
squar = a**2
cube = a**3
print("squar a number ",squar)
print("cube a number ",cube)'''

'''n1=int(input("eneter a number n1 "))
n2=int(input("eneter a number n2 "))
average = (n1+n2)/2
print("average ",average)'''

'''celsius = int(input("eneter a celsius "))
f = (celsius*9/5)+32
print("fahrenheit ",f)'''

'''length = float(input("enter a number"))
width = float(input("eneter a number"))
perimeter = 2*(length+width)
print("perimeter of rectangle ",perimeter)'''

'''n = int(input("eneter a number"))
if n%2==0:
    print("odd number =",n)
elif n%2!=0:
    print("even number =",n)
elif n==0:
    print("zero =",n)'''


'''n1=int(input("eneter a marks subject 1 "))
n2=int(input("eneter a marks  subject 2 "))
n3=int(input("eneter a marks  subject 3 "))

total = n1+n2+n3
average = total /3
percentage = (total-300)/1000
print("total marks = ",total)
print("average marks =",average)
print("percentage of marks =",percentage)'''

'''n1 = int(input("enter a number "))
n2 = int(input("eneter a number"))
sum = n1+n2
product = n1*n2
print("sum of number ",sum)
print("product of number",product)'''

'''n = int(input("eneter a number "))
squar = n**2
print("squar root ",squar)'''

'''hours = int(input("eneter a number "))
minutes = hours *60
print( minutes," minutes")'''

'''# Creating strings
name = "Python"
greeting = 'Hello'

# Printing
print(greeting, name)

# Accessing characters
print(name[0])   # First letter
print(name[-1])  # Last letter

# Slicing
print(name[0:3])  # Pyt
print(name[2:])   # thon'''
'''text= ("hello world")
print (text.upper())
print(text.lower())
print(text.strip())
print(text.split)
print (text.replace("python", "world"))'''


'''age = int(input("eneter a number "))
if age >=18 and age <=60:
    print("your any adult")
elif age <18:
    print("you are any childe")
else :
    print("your senior cityzen")'''



'''n = str(input("eneter a "))
print (n[0])
print(n[-1])'''

'''n = str(input("eneter a number"))
print(len(n))'''

'''n = "helloworld"
print(n[4:7])'''




'''n = "hello world"
print(n.replace("hello ", "java"))'''

'''n = "puthothytbtdddddddddddd5"
count =(n.count("t"))
print("number of t letters in ",count)
'''


'''n = float(input("enter a number"))
if n>0:
    print("postive")
elif n<0:
    print("negative")
else :
    print("zero")'''


'''n =int(input("eneter a number : "))
vote = True
if n>=19 and vote:
    print("yoyr eligible to vote ")
elif n<19:
    print("not eligibile ")
elif n>=19 and not vote:
    print("apply to the vote")'''


'''n = int(input("eneter a number"))
if n%2==0:
    print("even number: ",n)
elif n%2!=0:
    print("odd number: ",n)'''

'''n = float(input("enter a marks "))
if n >=90:
    print("GRADE A")
elif n>=75:
    print("GRADE B")
elif n>=50:
    print("GRADE C")
else :
    print("go to school regulary your fail")'''

'''n = input("eneter a ")
palindrome = (n[::-1])
if n==palindrome:
    print("its a palindrome ",palindrome)
elif n!=palindrome:
    print("its not a palindrome ",palindrome)

'''      


'''n = input("eneter a string ")
for vowel in ("a,e,i,o,u"):
    n =(n.replace(vowel,"*"))
print(n)'''

'''str1 =input("eneter a string").lower().replace(" "," ")
str2 = input("eneter a string ").lower().replace(" "," ")
if sorted(str1)==sorted(str2):
    print("these is a anagrams")
else:
    print("there not anagrams")'''

'''n1 = input("eneter a string ").__len__()
n2 = input("enetr a string ").__len__()
if n1 >n2 :
    print("n1 is longest : ",n1)
elif n1<n2:
    print("n2 is longest : ",n2)'''

'''sentence = input("Enter a sentence: ")
words = sentence.split()  # Split into words
longest_word = max(words, key=len)  # Find word with max length
print("Longest word:", longest_word)
print("Length:", len(longest_word))'''


'''a =int(input("eneetr a number")) 
b=int(input("eneetr a number"))
c= int(input("eneetr a number"))
if a>b and a>c:
    print("largest number",a)
elif b>a and b>c:
    print("largest",b)
else:
    print("largest",c)
'''


'''n = int(input("enter a year nuber : "))
if n%4==0:
    print("its a leap year :",n)
else:
    print("not a leap year : ",n)'''

'''bill = int(input("enter a number "))
if bill>500 :
    dicount = 0.20*bill
elif bill>200:
    dicount=0.10*bill
else:
    dicount=0
final_amount = bill-dicount
print("discount : ",dicount)
print("total bill is : ",final_amount)'''

'''n = input("enter a string ").lower()
if n in ("a,e,i,o,u"):
    print("vowel : ",n)
else:
    print("not a vowel : ",n)'''


'''sub1=float(input("enter a marks 1: "))
sub2=float(input("enter a marks 2: "))
sub3=float(input("enter a marks 3: "))

total = sub1+sub2+sub3
if total >=35:
    print("pass : ",total)
else:
    print("fail : ",total)'''
'''n = int(input("enter a number : "))'''
'''for i in range(1,n+1):
    for j in range(1,11):

        print(f"{i}*{j}={i*j}")'''

'''n = int(input("entr a number: "))
i = 1
sum = 0
while i<=n:
    sum+=i
    i+=1
    print("sum is : ",sum)

n = input("eneter a number").lower()
vowel = "aeiou"
count = 0
for i in n:
    if i in vowel:
        count+=1
    print("number of vowels ",count )'''
#finf the even and odd numbers 1 to n numbers 
'''n = int(input("eneter a numbewer: "))
i = 1
while i<=n:
    if i%2==0:
        print("even number :",i)
    else:
        print("odd number: ",i)
    i+=1'''

#Find the factorial number to n 
'''n = int(input("enter a number "))
i = 1
factor = 1
while i<=n:
    factor = factor*i
    i+=1
print("factor",factor)'''
'''import math
n = int(input ("eneter a number"))
print("factorialnumbers =[10,20,30,10,20]
total = sum(numbers)
print("total numbers ",total): ",math.factorial(n) )'''

#store 5 numbers in a list and print their sum
'''fruits = ["apple","bannan","grapes:"]
fruits[0]="orange"
print(fruits)
'''
'''#remov
n = ["blue","red","yellow","green"]
n.remove("blue")
print(n)
#add
n =["blue","orange","green"]
n.append("yeloww")
print(n)'''
'''n = input("enter a string only ")
print(n.upper())
print(n.lower())'''

'''n1 = int(input("enter a number "))
n2 = int(input("enter a number "))
sub=n1-n2
add=n1+n2
mul=n1*n2
div=n1/n2
print(sub,add,mul,div) ''' 
#simple interset 
'''pri = float(input("enter a number "))
vadi = float(input("enter a number "))
time = float(input("enter a time in years"))

interest=(pri*vadi*time)/100
print("simple interest ",interest)'''

'''day = int(input("enter a days "))
weeks = day/7
print("days into weeks ",weeks)'''

'''weeks= int(input("enter a weeks "))
day=weeks*7
print("weeks to day ",day)'''

''''year = int(input("enter a year "))''

if (year%4==0 and year%100!=0) or (year %400==0): 
    print ("leap year ",year)
else:
    print("its not a leap year ",year)'''

'''n = int(input("enter a number "))
sum =0
i = 1
while i<=n:
    sum=sum+i
    i=i+1
    print(sum)'''
'''num=[10,20,30,40,60]
su=sum(num)
print(su)'''

'''num1 =("hello world").upper() 
num2 = ("hello world").lower()
print(num1,num2)'''
#print even number
'''n =int(input("enter a number "))
i =0
while n>0:
        even=n%10
        if n%2==0:
          nums=[3,1,4,1,5]
nums.append(9)


nums.insert(1,2)
nums.remove(1)
nums.pop(-1)
nums.sort()
nums.sort(reverse=True)
b=nums
b.append(6)
print(b)
print(nums)      print("even ",even)
                n=n//10'''
'''n =[1,4,55,76,22]
while n>10:

    print(n)'''


'''n =1
while n<=20:
    if  n%3!=0:
        print("these number not divisible to 3 :",n )
    n=n+1'''
'''n=int(input("enter a number"))

while n>0:
    digits =n%10
    print(digits)
    n=n//10'''
'''n=int(input("eneter "))
i=1
factor =1
while i<=n:
    factor=factor*i
    i+=1
    print(factor)'''

'''n = int(input("enter a number"))

sum=0
while n>0:
    digit=n%10
    sum=sum+digit
    n=n//10
print(sum)


'''
'''n=1
even=0
odd=0
while n<=50:
    if n%2==0:
     even=even+1
    else:
       odd=odd+1
    n=n+1
print(even)
print(odd)'''


'''n=5
i=1
sum=0
while i<=n:
        sum=sum+i
        i=i+1
print(sum)'''
'''for i in range(1,21):
    if i==13:
        break
'''
'''n="hello world"
print(n.upper())
print(n.replace("hello","world"))
print(n.startswith("h"))
print(n.split())'''

'''name=["akhil","sai","ram","vasuuu"]
for i in name:
    if i.lower().startswith("a"):
     print(i)'''

#factorial find out
'''n=5
factor=1
i=1
while i<=n:
    factor=factor*i
    i=i+1
print(factor,)'''
'''fact=1
for i in range(1,6):
    fact=fact*i
print(fact)'''
#find out the vowel count
'''n=(input("")).lower()
vowels = "aeiou"
count=0
for i in n:
    if i in vowels:
     count=count+1
print(count)'''

'''length=int(input("eneter a number"))
width=int(input("enter a number"))'''
#function useing table
'''def m(n,i):
    return n*i 
for i in range(1,11):
print(m(5,i))'''
'''nums=[3,1,4,1,5]
nums.append(9) #add


nums.insert(1,2)#add at postion
nums.remove(1) #remove
nums.pop(-1) # remove at postion
nums.sort() # asc order
nums.sort(reverse=True) # desc order
b=nums #copy and append
b.append(6)
print(b)
print(nums)'''

#tuple questions 
'''p=(10,20,30,40)
print(p*4)
t=(1,2,3,4,5)
print(t[1:-1])
print(t[::-1])
c=(10,20,30,40,50)
print(50 in c)

t1=(1,2,3)
t2=(4,5,6)
print(t1+t2)

m=(23,44,54,432)
print(max(m))
print(min(m))
m1=100,
print(type(m1))
print(sum(m))

fr=("apple","bannan","cherry")
print("bannan" in fr)
print(fr[-1])'''
#tuple 
'''
tuple=(10,20,30,40)
print(tuple[1])
print(tuple[::-1]) 
t1=(1,2,3)
t2=(4,5,6)
print(t1+t2)
print(max(tuple))
print(min(tuple))
b=100,
print(type(b))
fruit=("apple","banana","cherry")
print("banana" in fruit)
g=(1,2,3,4,5,6)
print(g[1:-1])
print(g*3)'''

#set questions 

'''s={10,20,30,40}
s.add(50)
s.remove(20)
print(s)
a={1,2,3,4}
b={3,4,5,6}
print(a|b)
print(a-b)
print(b-a)
f1={10,20,30,10,20,40}
print(f1&f1)    
print(a^b)
b=set()
print(type(b))'''
#dictionary operations 
'''d={"name":"akhil ","age":"22"}
print(d["name"])
print(d["age"])
d["city"]="hyd"
print(d)
del d["city"]
print(d)
print(d.keys())
print(d.values())
print(d.items())'''

'''d={"name":"akhil","age":"22","city":"hyd"}
print(d)
print(d["city"])
d["age"]="23"
print(d)
d["course"]="python"
print(d)
del d["city"]
print(d)
print(d.keys())
print(d.values())
print(d.items())
print("name" in d)
d={}
print(type(d))
'''
'''n=int(input("enter a number"))

for i in range(1,11):
'''
#functions write ,read , add and find the length
'''with open ("info.txt","w") as f:
    f.write("name:akhil\n")
    f.write("age:33")
   
with open ("info.txt","r") as f:
    cont=f.read()
char_len=len(cont)
print(cont)    
print(char_len)'''


'''n=int(input("enter a number"))
fac=1
for i in range(1,n+1):
    fac=fac*i
print(fac)
'''


'''n={"name":"sai","age":44,"gender":"m"}
print(n["name"])
n["pace"]="hyd"
print(n)
n["pace"]="viz"  
print(n)  
del n["age"]
print(n)  
n.pop("pace")
print(n)   

for key, value in n.items():
    print(key,":",value)'''

'''base=float(input("enter a base : "))
height=float(input("enter a height"))
area=0.5*base*height
print("area of triangle ",area)'''

'''grams=int(input("enter a number"))
kgs=grams//1000
rem_grams=grams%1000
print(f"{kgs} Kgs {rem_grams} Grams")'''

'''mints=int(input("enter a number"))
hous=mints//60
rem_min=mints%60
print(hous, "hourse",rem_min,"mintues")'''

'''month=int(input("enter a number"))
if month in (1,3,5,7,8,10,12):
    print("31 DAYS")
elif month in (4,6,9,11):
    print("30 DAYS")
elif month in 2:
    print("28 DAYS OR 29 DAYS")'''


'''n=int(input("enter a number"))
if 1<= n <=10 and n%2==0:
    print("these is number between 1 and 10 , and even number also")
else:
    print("these number not a range between 1 and 10")'''
'''
age=int(input("enter a Age: "))
member=input("enter YES or NO : ")
if member=="yes":
    if age>18:
        price=1200
    else:
        price=800
else:
    if age >=18:
        price=2000
    else:
        price=1000
print("Age :",age)
print("Member: ",member)
print("Ticket price : Rs.",price) '''     

#factorial is 
'''n=int(input("enter a number"))
fact=1
i=1
while i<=n:
   
    fact=fact*i
    i=i+1
print(fact)'''


'''n=int(input("enter a number : "))
sum=0
while n>0:
    digit=n%10
    sum=sum+digit
    n=n//10
print(sum)'''

'''n=input("enter a number")
if n==n[::-1]:
    print("palindrome number")
else :
    print("not a palindrome number")'''

'''n=input("enter a chr").lower()
vowel=["a","e","i","o","u"]
if n in vowel:
    print("its a vowel : ")
else:
    print("its not a vowel")'''

#reverse a number


'''n=12345
sum=0
while n>0:
    digit=n%10
    sum=sum+digit
    n=n//10
print(sum)
'''
'''i=1
n=10

while i<=n:
    
    mul=i*3
    i=i+1
print(mul)'''



