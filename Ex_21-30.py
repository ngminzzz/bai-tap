# 21. Write a Python function to convert a given string to all uppercase if it contains at least 2
# uppercase characters in the first 4 characters.
def to_upper_if_two_capitals(s):
    # dem so ki tu in hoa trong 4 ki tu dau
    count = 0
    for ch in s[:4]:
        if ch.isupper():
            count += 1
    # neu co it nhat 2 ki tu in hoa => in hoa toan bo
    if count >= 2:
        return s.upper()
    else:
        return s


print(to_upper_if_two_capitals("PyThon"))
print(to_upper_if_two_capitals("PythoN"))
print(to_upper_if_two_capitals("JAVAcode"))
print(to_upper_if_two_capitals("javaCode"))

# 22.Write a Python program to sort a string lexicographically.

s = input("Enter a string: ")

# sap xep the bang chu cai
sorted_str = ''.join(sorted(s))
print("chuoi khi sap xep:", sorted_str)

# 23. Write a Python program to remove a newline in Python.

d = input("Enter a string: ")
# xoa ki tu xuong dong cua chuoi
result = d.replace("\n", "")
print("chuoi sau khi xuong dong:", result)

# 24. Write a Python program to check whether a string starts with specified characters.

e = input("Enter a string: ")
# nhap tu can kiem tra
prefix = input("ki tu can kiem tra:")
# ktra cem co bat dau bang prefix ko
if e.startswith(prefix):
    print(f"chuoi bat dau bang'{prefix}'.")
else:
    print(f"chuoi khong bat dau bang'{prefix}'.")

# 25. Write a Python program to create a Caesar encryption.
# Note : In cryptography, a Caesar cipher, also known as Caesar's cipher, the shift cipher, Caesar's
# code or Caesar shift, is one of the simplest and most widely known encryption techniques. It is a
# type of substitution cipher in which each letter in the plaintext is replaced by a letter some fixed
# number of positions down the alphabet. For example, with a left shift of 3, D would be replaced
# by A, E would become B, and so on. The method is named after Julius Caesar, who used it in his
# private correspondence.

# 26. Write a Python program to display formatted text (width=50) as output.

import textwrap

text = input("van ban:")
# dinh dang van ban theo chieu rong toi da
formatted_text = textwrap.fill(text, width=50)
print("\nvan ban sau dinh dang:")
print(formatted_text)

# 27. Write a Python program to remove existing indentation from all of the lines in a given text.

import textwrap

text = """
    Hom nay an gi.
        an com tam.
    khong an bun!
"""
# xoa thutj le
result = textwrap.dedent(text)
print("van ban sau thut le:")
print(result)

# 28. Write a Python program to add prefix text to all of the lines in a string.

text = """Hom nay an gi.
an com tam.
khong an bun!"""
#nhap prefix
prefix = input("nhap prefix:")
#them prefix vaof cac dong
result = textwrap.indent(text, prefix)
print("van ban sau khi them:")
print(result)

# 29. Write a Python program to set the indentation of the first line.

def indent_first_line(text, spaces):
    #tach van ban thanh cac dong
    lines = text.splitlines()
#nau van ban co it nhat mot dong them khoang trang cho dong daua
    if lines:
        lines[0] = " " * spaces + lines[0]
    #ghep thanh chuoi
    return "\n".join(lines)
text = """Hom nay an gi.
an com tam.
khong an bun!"""

spaces = int(input("nhap khoang tra can thut:"))
result = indent_first_line(text, spaces)

print("\nvan ban sau khi them:")
print(result)

# 30. Write a Python program to print the following numbers up to 2 decimal places

numbers = [3.1415926, 1.98765, 7, 123.4567]
print(" in cac so voi 2 chu so thap phan:")
for num in numbers:

    print("{:.2f}".format(num))