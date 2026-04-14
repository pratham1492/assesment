string=input("Enter a string=")
if len(string) < 3:
    result = string
else:
    if string[-3:] == "ing":
        result = string + "ly"
    else:
        result = string + "ing"
print(result)