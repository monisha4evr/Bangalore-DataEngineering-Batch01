Module: 
    - normal .py file 
    - that may contain reusable code 

it can contain :
    1. variables 
    2. functions
    3. classes 

types of modules: 
1. built-in - already avaible in python
2. user defined - created by developer
3. external modules - install in seperate 


built in modules:

math 


from math import *
print(sqrt(25))

import math  as m
print(m.sqrt(25))

import math 

print(math.sqrt(25))
print(math.factorial(5)) 

from math import sqrt
print(sqrt(25))

import datetime 
current=datetime.datetime.now()
print(current)
print(current.day)
print(current.month)
print(current.year)

import os 
print(os.getcwd)


import calculation as c 

print(c.add(5,10))
print(c.multiply(5,10))

#external Module:
pip -> python install manager 

pip install numpy
pip install pandas


Regex => Regular expression
----------------------------

 => search,validate,extract pattern from string 

alaphate/number @ gmail .com /co .in



re.match() => check pattern only at begining 
re.search() => it find match anywhere 
re.findall()=> return all matches 

text="Python is easy, python is interesting and i love python"
import re 
print(re.match("python",text))
print(re.search("python",text))
print(re.findall("python",text))

metacharacters 

^ => start with
. => any character except new line 
$ => ends with 
* => zero or more 
+ => one or more 
? => zero or one 
{n}=> extacly n number  {10}
[]=> character set [a-zA-Z0-9]


import re
lst="python java php pandas"
print(re.findall(r"\bp\w*",lst))

text="python programming 123 , java 1567"
print(re.findall(r"\d+",text))


import re
a="*sai@gmail.com"
pattern=r"[a-zA-Z0-9._]+@[a-zA-z]+.[a-zA-Z]{2,}$"
if re.fullmatch(pattern,a):
   print("valid")
else:
   print("invalid")


validate indian mobile number using regex