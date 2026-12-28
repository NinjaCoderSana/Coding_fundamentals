score = int(input("Score: "))
if (score >= 90 and score <= 100):
    print("Grade : A")
elif (score >= 75 and score <= 89):
    print("Grade : B")
elif (score >= 60 and score <= 74):
    print("Grade : C")
elif (score >= 50 and score <= 59):
    print("Grade : D")
elif score > 100:
    print("Invalid score")
else:
    print("Grade : F")
