s = input("Enter a string: ").lower().replace(" ","")
# s.lower() # changing to lower case bcz python is case sensitive
# s.replace(" ","") # replace spaces with original string -> it would be -> amanaPlanacanalpanamA
rev = ""
for ch in s:
    # conditon for spaces -> skip the spaces
    if ch == " ":
        continue
    rev = ch + rev # in case of rev we are getting the string without spaces
# print(rev)
# print(s)
if rev == s:
    print("Palindrome")
else:
    print("Not a Palindrome")