# 2. program that finds the largest among three number
python = int(input("enter python your marks: "))
english = int(input("enter english your marks: "))
computer = float(input("enter computer your marks: "))
if python >= english and python >= computer:
    print("python is largest your marks")
elif english >= computer and english >= python:
    print("english is largest your marks")
else:
    print("computer is largest your marks")
