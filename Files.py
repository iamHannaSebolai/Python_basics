# =================================
#       working with files
#           3-11-2025, 09h15
# =================================


# open a file 
# 'w' allows one to write or add information inside the file
myFile = open('myfile.txt', 'w')

# check name of the file
print('Name:',myFile.name)

# check if the file is closed 
print("IS closed:", myFile.closed)

# check if you are writing in filing, for example
print("Is open:",myFile.mode)

# add information to the file
myFile.write("It is Monday, it is going to be a hectic day.\n")
myFile.write("Monday motivation: Don't stress, Friday is tomorrow.\n")

# close the file 
myFile.close()
print("Is closed:", myFile.closed)

# in order to use a closed file, you need to reopen it
# use "a", to append or add information to exisiting file that was closed
myFile = open('myFile.txt','a')
myFile.write("Keep going my child.\n")



myFile.close()

# read from file 
# 'r+' is used for displaying or reading the information from the file to the console or terminal 
myFile = open('myfile.txt', 'r+')
text = myFile.read(200)
print("File content\n",text)
