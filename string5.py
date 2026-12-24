words = input("Words:").split()  #split s into words
w = input("Target:") 
count = 0
for word in words:
    if word == w:
        count = count + 1
    
print(count)
