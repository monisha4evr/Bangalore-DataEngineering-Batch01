function 
    # Resuable block of Code 
    # to perform some specific Task 

Syntax: 

# declaration/definition
def function_name():
    # statement  

# function calling 
function_name()

def greet():
    print("Welcome to Function in Python ")

greet()
greet()
greet()
greet()
greet()

types: 
1. built -in  function -  input(),print()
2. user defined function 
3. lambda 
4. recursion 


user-defined function 

    # created by programmers based on their requirement 

Argument: Actual value 
parameter: Alias Name 


def add(a,b):
    print(a+b)

add(10,20)

return =>  pass the result and come out from the function



def add(a,b):
    print("i am inside the Function")
    return a+b 
    print("Welcome to the Function")

print(add(20,10))


def add(a,b):
    print("i am inside the Function")
    return a+b 
    print("Welcome to the Function")

x=10
y=20
print(add(x,y)) 



 4 types
    1. witout  Argument - without Return
    2. without Arguments - with return 
    3. with Argument - without Return 
    4. with Arguments - with Return 



 1. witout  Argument - without Return 


def greet():
   print("this is Example for Function")

greet()

 2. without Arguments - with return


x=10
y=20 
def add():
   return x+y

res=add()
print(res)


def add():
    x=10
    y=20 
    return x+y

res=add()
print(res)

def add():    
    return 50+30

print(add())


3. with Argument - without Return  

def mul(a,b):
   print(a*b)

print(mul(12,5))



 4. with Arguments - with Return  

def calculation (operator,a,b):
   if operator == '+':
      return a+b
   elif operator == '-':
        return a-b 
   elif operator == '*':
        return a*b 
   else :
      return "No Operation"

print(calculation('+',10,20))
print(calculation('*',10,20))
print(c)
c=100
def calculation (operator,a,b):
   c=50
   if operator == '+':
        c+= a+b
   elif operator == '-':
        c= a-b 
   elif operator == '*':
        c= a*b 
   else :
        c= "No Operation"
   return c

#print(c)
print(calculation('+',10,20))
print(calculation('*',10,20))



Argument Types: 
---------------- 

1. positional argument 
2. keyword argument 
3. default argument 
4. arbitary argument 

1. Positional Argument
    # arguments are passed based on their Position(order)

def add(a,b):
    print(a)
    print(b)
    print(a+b)

add(89,20)

2. Keyword Argument 

def add(a,b,c,d):
    print(a)
    print(b)
    print(c)
    print(d)
    print(a+b+c+d)

add(b=89,d=20,c=30,a=40)
add(b=89,d=20,o=30,a=40) # TypeError: add() got an unexpected keyword argument 'o'


def add(a,b):
    print(a)
    print(b)

add(10) # TypeError: add() missing 1 required positional argument: 'b'
add(10,20,30) # TypeError: add() takes 2 positional arguments but 3 were given

# parameter and Argument count must be same

3. default argument 


def add(a,b,c=0,d=None):
    print(a)
    print(b)
    print(c)
    print(d)

add(10,20)
add(10,20,50)
add(10,20,50,60)

4. arbitary argument  (packing the variable)
    1. *  - store rest of the values to the single variable
    2. ** - 

def sample(x,z,*y):
    print(x)
    print(z)
    print(y)

sample(1,2,3,4,5,6)

def sample(x,z,**y):
    print(x)
    print(z)
    print(y)

sample(x=1,z=2,a=3,b=4,c=5,y=6)

def test(a,b,c):
    print(a)
    print(b)
    print(c)

test(30,c=20,b=80)
test(c=10,20,30) # SyntaxError: positional argument follows keyword argument


# positional only
def test(a,b,c,/):
    print(a)
    print(b)
    print(c)

test(30,20,80)
test(30,c=20,b=80) # TypeError: test() got some positional-only arguments passed as keyword arguments: 'b, c'


def test(a,/,b,c):
    print(a)
    print(b)
    print(c)

test(30,c=20,b=80)


# Keyword only
def test(a,*,b,c):
    print(a)
    print(b)
    print(c)

test(30,c=20,b=80)
test(30,20,80) # TypeError: test() takes 1 positional argument but 3 were given



def samp(a,*b):
    print(a,b)

samp(10,20,30,40)


lambda function: 
-----
anonymous function 
simple operation 

def add(a,b):
    print(a+b)

add(10,20) 
print(type(add))

Syntax: lambda argument:expression 
it accept n number of argument 
it automatically returns the value after performing the experssion

a=10
print(type(a)) 


add1=lambda a,b,c,d,e:a+b+c+d+e

print(type(add1))
print(add1(1,2,3,4,5))


check=lambda x: "Even" if x%2==0 else "Odd"
print(check(12))
print(check(11))

list Comprehension 
-------------------


a=[1,2,3,4,5,6]
print([ i for i in a if i %2 == 0])

print([ i*i for i in a if i >2])

Task 1: Even and odd 

# 1 Even 3 Even 

print(["even" if i %2==0 else i for i in range(1,6)])

# dictionary comprehension
print({
    i:i*2 for i in range(1,6)
 })


map 

filter 
reduce 

map 
=> iterate over every element in list and return new list 
=> length of original list and newly returned list is same 
=> it return as map object

Syntax: map(function,iterable)


a=[1,2,3,4,5]

print(list(map(lambda i:i*2,a)))

a=['apple','orange','banana']
print(list(map(str.upper,a)))
print(list(map(len,a)))

#output(2,4,6,8,10)


filter method : 
    it filter value based on condition 
    => length of original and returned list may vary

Syntax: filter(function, iterable )
a=[1,2,3,4,5]
print(list(filter(lambda i : i%2==1,a)))

from functools import reduce 

a=[1,2,3,4,5]
print(reduce(lambda a,c:a+c , a))

a=0 , c=1 0+1 1 a=1 
a=1 , c=2 1+2 3 a=3 


recursion 
    - Function call itself 

5! = 5*4*3*2*1 

def fact(n):
    if n==1 :
        return n 
    return n * fact(n-1)

print(fact(5))

5 * fact(5-1) 
4 * fact(4-1)
3 * fact(3-1)
2 * fact(2-1)
1

5*4*3*2*1 


Generator:
----------
- special function 
- returns one value at the time 
yield is used to return value .   

- pause and play 

def number():
    return 10
    return 20
    return 30

print(number())


def number():
    return 10  # terminate the function
    print("welcome")
    print("python Program")

print(number())

def number():
    yield 10
    yield 20
    yield 30

res=number()
print(next(res))
print(next(res))
print(next(res))


def number():
    for i in range(1,11):
        yield i 

for num in number():
    print(num) 


Decorators 
    - used to modify or extend the behavior of another function 
without changing its original code

denoted by @ 


def my_decorator(func):
    def wrapper():
        print("Before Function")
        func()
        print("After Function")
    return wrapper 

@my_decorator
def greet():
    print("Hi , I am Original Function")

greet()



1. Reverse the string  without built-in  

a="madam"

# print(a[::-1])
rev=''
for i in a:
    rev=i+rev 

print(rev)
if a == rev :
    print("Palindrome")
else:
    print("Not a Palindrome")
print("rev")

2. count vowels:

count=0
a="pineapple"
for i in a:
    if i in 'aeiou':
        count+=1
        print(i)

print("Total vowels in string",count)


3. sorting
a=[60,10,30,40]
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i] >a[j]:
            temp = a[i]
            a[i]=a[j]
            a[j]=temp 
print(a)

a=[60,10,30,40]
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i] >a[j]:
            temp = a[i]
            a[i]=a[j]
            a[j]=temp 
print(a)

for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i] <a[j]:
            temp = a[i]
            a[i]=a[j]
            a[j]=temp 
print(a)