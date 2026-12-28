# 3. program that checks whether a word is a palindrome
num = input("enter a integer")
reverse_num = num[::-1]
if num == reverse_num:
    print("number is a palindrome")
else:
    print("number is not palindrome")

# [::-1] it is python method used to reverse data it work with string and lists
# but also worked for me with an integer because python saves the input as string
