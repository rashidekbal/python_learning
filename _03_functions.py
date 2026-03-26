def add(num1,num2):
    return num1+num2    
def add(num1=0,num2=0):
    return (num1+num2)

def add(*args):
    return sum(args)

def sub(num1,num2):
    return num1-num2

print(add(55,58))
#default parameter
print(add())
#named parameter
print(add(55,65,89,78,45,12))
print(sub(num2=55,num1=65))
def kwargs_func(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}=>{value}")
kwargs_func(name="rashid")