string=input("Enter a string=")
substring=input("Enter a substring=")
count=0
for i in range(len(string)):
    if string[i:i+len(substring)]==substring:
        count = count + 1
print("Occurrences:",count)