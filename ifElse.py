# ----- ===ELSE IF statement=== ---------
#syntax = elif another_condition:

score = input("Enter your math marks: ")

score = int(score)

if score>=90 and score<=100:
    print("You have achieved Outstanding results")

elif score >=80 and score<=89:
    print("You have achieved Excellent results")

elif score >=70 and score<=79:
    print("You have achieved Good results")

elif score >=60 and score<=69:
    print("You have achieved Statisfactory results")

elif score >=50 and score<=59:
    print("You have passed")

else:
    print('You have failed')


