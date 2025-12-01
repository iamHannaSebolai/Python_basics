# a block of code that can perform computations
# it works once called
# it can be reused

def sayHello():
  print("Hy, I am learning functions in python")

#sayHello()

def greetings(name):
  print(f"Hello {name}")

#greetings("Hanna")
#greetings("Gayle")
#greetings("Olerato")


def sum_of_num(a , b):
  addition = a + b
  return addition
total = sum_of_num(10,5)
#print(total) 
#sum_of_num(7,5)
#sum_of_num(10,10)


def subtract(x , y):
  subtraction = x - y
  return subtraction

output = subtract(14,5)
print(output)