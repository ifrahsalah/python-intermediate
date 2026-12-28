# 4. program that counts vowels in a sentence
sentence = input("enter a sentence:")
count = 0
for word in sentence:
    if word == "a" or word == "e" or word == "i" or word == "o" or word == "u":
        count = count + 1
print("total vowels:", count)
