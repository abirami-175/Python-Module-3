def remove(text):
    n = int(input("Enter the index to remove: "))
    a = ""
    for i in range(len(text)):
        if i != n:
            a += text[i]
    return a


user_str = input("Enter a string: ")
print("Modified string:", remove(user_str))
