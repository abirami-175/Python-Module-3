# Module-3
# 🧹 Strings-Remove Nth Index Character from a String

## 🎯 Aim
To write a Python program that accepts a string and removes the character at a specified index.

## 🧠 Algorithm
1. Define a function named `remove` that takes the input string as an argument.
2. Read the index `n` from the user input.
3. Initialize an empty string `a` to store the new string.
4. Iterate over each index of the string using a `for` loop.
5. Check if the current index `i` is not equal to `n`.
6. If `i != n`, append the character at index `i` to string `a`.
7. After the loop, return the modified string `a`.
8. Print the final result.

## 💻 Program

File: [Question-1.py](Question-1.py)

```python
def remove(text):
    n = int(input("Enter the index to remove: "))
    a = ""
    for i in range(len(text)):
        if i != n:
            a += text[i]
    return a

user_str = input("Enter a string: ")
print("Modified string:", remove(user_str))
```

## Output

![Question-1.py Output](Question-1-output.png)

## Result

Thus the Python program to remove the nth index character from a string was executed and verified successfully.
