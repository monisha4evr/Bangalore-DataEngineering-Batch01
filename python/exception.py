print(10/0) # ZeroDivisionError: division by zero

print("10"+20)  # TypeError: can only concatenate str (not "int") to str 

print(int("abc"))  # ValueError: invalid literal for int() with base 10: 'abc'  



try - code that may have change to Generate an error 
except - block contains the code that handles exception
else - if there is no error occur
finally - Execute Everytime
raise - custom 


Types of Exception 
1. generic 
2. specific 

try :
    a=10
    b=0
    print(a/b)
except ZeroDivisionError: 
    print("cannot divide by Zero")
except ValueError,TypeError:
    print("Error Occured")

try :
    a=10
    b="20"
    print(a+b)
except ZeroDivisionError: 
    print("cannot divide by Zero")
except ValueError,TypeError:
    print("Error Occured")


try :
    a=10
    b=int("apple")
    print(a+b)
except ZeroDivisionError: 
    print("cannot divide by Zero")
except TypeError:
    print("Error Occured")
except Exception as e :
    print("Errror occured: ",e)


try :
    a=10
    b=10
    print(a/b)
except ZeroDivisionError: 
    print("cannot divide by Zero")
else: 
    print("No Error ")


try :
    a=10
    b=0
    print(a/b)
except ZeroDivisionError: 
    print("cannot divide by Zero")
else: 
    print("No Error ")
finally:
    print("i run everytime")




age=15 
if age <18 :
    raise ValueError("Age must be 18 or above")

class AgeLimit(Exception):
    pass 

def checkage(age):
    if age<18:
        raise AgeLimit("Below 18 ")
    else:
        print("above 18")

try :
    checkage(15)
except Exception as e:
    print(e)


