string=input("Enter a string=")
not_pos = string.find("not")
poor_pos = string.find("poor")
if not_pos != -1 and poor_pos != -1 and not_pos < poor_pos:
    result = string[:not_pos] + "good" + string[poor_pos + 4:]
else:
    result = string
print(result)