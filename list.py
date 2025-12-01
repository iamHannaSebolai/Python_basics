fruits = ["Apple","Orange","Grapes","Pears"]
print(fruits[1])

# ===== lIST METHODS ======

# -----1.ADD ITEM TO LIST -----
fruits.append("Mangoes")
print(fruits)

# -----2.remove item from list -----
fruits.remove("Grapes")
print(fruits)

# -----3.Add list using index -----
fruits.insert(2,"Strawberries")
print(fruits)

# -----4. remove item based on index -----
fruits.pop(2)
print(fruits)

# -----5. replace the item at that index -----
fruits[3] = "blueberries"
print(fruits)