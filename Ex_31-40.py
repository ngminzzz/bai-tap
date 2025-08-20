# 31. Write a Python program to print the following numbers up to 2 decimal places with a sign.

numbers = [3.14159, -7.5, 0, 123.4567, -0.9876]
print(" in cac so voi 2 chu so thap phan, kem dau:")
for num in numbers:
    print("{:+.2f}".format(num))

# 32. Write a Python program to print the following positive and negative numbers with no
# decimal places.

numbers = [3.14159, -7.89, 0, 123.4567, -0.9876]
print(" in cac so voi 0 chu so thap phan:")
for num in numbers:
    print("{:.0f}".format(num))


# 33. Write a Python program to print the following integers with zeros to the left of the specified
# width.

numbers = [3.1415926, 1.98765, 7, 123.4567]
for num in numbers:
    print("{:04d}".format(num))

# 34. Write a Python program to print the following integers with '*' to the right of the specified
# width.

numbers = [3.1415926, 1.98765, 7, 123.4567]
for num in numbers:
    print("{:*<5d}".format(num))

# 35. Write a Python program to display a number with a comma separator.

number = 1234567
print(f"{number:,}")

# 36. Write a Python program to format a number with a percentage.

number = 0.25
print("{:.2%}".format(number))

# 37. Write a Python program to display a number in left, right, and center aligned with a width of
# 10.

number = 123

print("{:<10}".format(number))
print("{:>10}".format(number))
print("{:^10}".format(number))

# 38. Write a Python program to count occurrences of a substring in a string.

text = "hello world, hello Python"
substring = "hello"
count = text.count(substring)#tra ve so lan chuoi con xuat hien trong chuoi chinh
print("chuỗi", substring, "xuất hiện", count, "lần trong chuỗi.")

# 39. Write a Python program to reverse a string.

text = "Python"
reversed_text = text[::-1]
print("chuỗi đảo ngược:", reversed_text)

# 40. Write a Python program to reverse words in a string

text = "minhbrovjp"
words = text.split()