#==== for loops ====
# used to iertate over elements of a sequence such as lists, tuple,string, dictionary or any iterable


# print numbers 0-9
#for y in range(0,10):
    #print(y)


days = ["Mon","Tues","Wed","Thurs","Fri","Sat","Sun"]

#======= Break statement ========
# With the break statement we can stop the loop before it has looped through all the items:
#for d in days:
#   if d=="Fri":
#       print("Woza, weekend")
#       break
#   print(d)


# ======= Continue statement ========
#--- With the continue statement we can stop the current iteration of the loop, and continue with the next:
#for d in days:
  #  if d =="Tues":
   #     continue
  #  print(d)

num = [0,1,2,3,4,5,6,7,8,9,10]
for item in num:
    if item ==0 or item==2 or item==4 or item==6 or item==8 or item==10:
        print(item)
    elif item==1 or item==3 or item==5 or item==7 or item==9 or item==11:
        continue
    


"""
for y in range(0,11):
    if y == 0:
        print(y)
    elif y==1:
        continue
    elif y==2:
        print(y)
    elif y==3:
        continue
    elif y==4:
        print(y)
    elif y==5:
        continue
    elif y==6:
        print(y)
    elif y==7:
        continue
    elif y==8:
        print(y)
    elif y==9:
        continue
    else:
        print(y)
""" 
    