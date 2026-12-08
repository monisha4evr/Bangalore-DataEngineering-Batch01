 - process of creating , reading, writing or modifying files 

Types of Files:
1. text file - readable text format
2. Binary file  (Store data in Binary format ) eg: images,audio, video


operation:

mode: 

r => reading exsisting file 
w => write,create or overwrite
a => append the data at the end 
x => create a new file 
r+ => read and write 
w+ => write and read 
a+ => append and read 

rb -> read binary 
wb -> write binary 
ab -> append binary 


Syntax: 

variable =open("filename","mode")
variable.close()


to write content in file: 
1. write() => single line 
2. writelines()

f=open("nitila.txt",'w')
f.write("Python Programming")
f.close()

f=open("nitila.txt",'w')
f.write("Welcome \nto \nPython Programming")
f.close()

fruits=["apple\n","orange\n","banana\n","grapes\n"] 
f=open("shyam.txt",'w')
f.writelines(fruits)
f.close()


# read content from file 
1. read()
2. readline() # read from cursor point to end of the line
3. readlines() 

f=open("shyam.txt","r")
print(f.read())
f.close()

f=open("nitila.txt","r")
print(f.readline())
f.close()


f=open("nitila.txt","r")
print(f.read())
f.close()

f=open("nitila.txt","r")
print(f.readlines())
f.close()


f=open("nitila.txt","a")
f.write("\nWelcome to Data Engineering")
f.close()


file=open("nitila.txt","r")
for i in file:
 print(i)

file.close()


file=open("nitila.txt","r")
print(file.read(7))

file.close()


tell() -> it return  current cursor position
seek() -> it changes cursor position 


file=open("nitila.txt","r")
print(file.tell())
file.read(8)
print(file.tell())
file.seek(10)
print(file.tell())
file.close()


with 
     - it automatically close after the execution 

with open("shyam.txt","r") as f:
    print(f.tell()) 
    f.seek(7)
    print(f.tell()) 
    print(f.readline())

import os 
if os.path.exists("shyam123.txt"):
   print("Exists")
else:
   print("no")

import os
print(os.getcwd())
print(os.listdir())



