greetings = "Hello CodeTribers!"
greetings1 = "hello CodeTribers!"
greetings2 = "hello codeTribers!"
age = 19

# string methods

# ====== 1.concatenation ======
print(greetings + " " +"Today we are going to learn Python")

name = "Lolly"
age = str(age)

#concatenation option 1
print("Hi guys, my name is" + " " + name + " " + "and I am" + " " + age + " " + "years old.")

#concatenation option 2
print(f'Hi guys, my name is {name} and I am {age} years old.')



# ====== 2.Capitilise ======
print(greetings1.capitalize())


# ====== 3.UPPER ======
print(greetings2.upper())

# ====== 4.lower ======
print(greetings2.lower())

# ====== 5.swapcase ======
print(greetings2.swapcase())

# ====== 6.number of characters in strinh ======
print(len(greetings))


print(greetings.replace("CodeTribers!", "World"))