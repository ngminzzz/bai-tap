# 41. Write a Python program to strip a set of characters from a string.

text = "***minhbrovjp***"
chars_to_strip = "*"
#loai bo ki tu dau va cuoi
stripped_text = text.strip(chars_to_strip)
print("ketqua:", stripped_text)

# 42. Write a Python program to count repeated characters in a string.
# Sample string: 'thequickbrownfoxjumpsoverthelazydog'
# Expected output :
# o 4
# e 3
# u 2
# h 2
# r 2
# t 2

text = 'thequickbrownfoxjumpsoverthelazydog'
#luwu so lan xuat hien
count_chars = {}
#dem ki tu
#neu ki tu da co tang 1 lan
#chua co gan gtri 1
for char in text:
    if char in count_chars:
        count_chars[char] += 1
    else:
        count_chars[char] = 1
print("cac ki tu xuat hien:")
#in ki tu
for char, count in count_chars.items():
    if count > 1:
        print(char, count)

# 43. Write a Python program to print the square and cube symbols in the area of a rectangle and
# the volume of a cylinder.
# Sample output:
# The area of the rectangle is 1256.66cm2
# The volume of the cylinder is 1254.725cm3

area = 1256.66

volume = 1254.725

print(f"dien tich chu nhat la {area} cm\u00B2")
print(f"chu vi hinh tru {volume} cm\u00B3")

# 44. Write a Python program to print the index of a character in a string.
# Sample string: w3resource
# Expected output:
# Current character w position at 0
# Current character 3 position at 1
# Current character r position at 2
# - - - - - - - - - - - - - - - - - - - - - - - - -
# Current character c position at 8
# Current character e position at 9

text = "w3resource"
for i in range(len(text)):
    print(f"Current character {text[i]} position at {i}")

# 45. Write a Python program to check whether a string contains all letters of the alphabet.

import string
text = "Tang Ban Mot Bo Nem Chua"
#chuyen ve chu thuong de so sanh
text_lower = text.lower()
#tao tap howp cac chu cai trong chuoi
letters_in_text = set(text_lower)
#tap hop alphabet
alphabet = set(string.ascii_lowercase)
if alphabet <= letters_in_text:
    print("Chuỗi chứa tất cả các chữ cái trong alphabet.")
else:
    print("Chuỗi không chứa tất cả các chữ cái trong alphabet.")

# 46. Write a Python program to convert a given string into a list of words.
# Sample Output:
# ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog.']
# ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the', 'lazy', 'dog.']

text = "The quick brown fox jumps over the lazy dog."
words = text.split()
print(words)

# 47. Write a Python program to lowercase the first n characters in a string.

text = "PYTHON Programming"
n=6
#lay ki tu dau tien va di chuyn thanh chu thuong
first_n_lower = text[:n].lower()
#giu nguyn phancon laij cua chuoi
rest = text[n:]
#ghep lai
result = first_n_lower + rest
print(result)

# 48. Write a Python program to swap commas and dots in a string.
# Sample string: "32.054,23"
# Expected Output: "32,054.23"

text = "32.054,23"
#thay dau cham tam thoi
temp = text.replace(".", "#")
#thay dau phay thanh dau cham
step2 = temp.replace(",", ".")
#thay ki tu tam thowi thanh dau ,
result = step2.replace("#", ",")
print(result)

# 49. Write a Python program to count and display vowels in text.

text = "Hello World"
vowels = "aeiouAEIOU"
#khowi tao de dem
count_vowels = {}
for char in vowels:
    if char in count_vowels:
        count_vowels[char] += 1
    else:
        count_vowels[char] = 1
print("nguyen am trong chuoi:")
for char, count in count_vowels.items():
    print(vowels, count)

# 50. Write a Python program to split a string on the last occurrence of the delimiter.

text = "www.example.com"
delimiter = "."
#rsplit voi maxsplit=1-> tach tu cuoi chuoi chi tach moi lan
result = text.rsplit(delimiter, 1)
print(result)
# 51. Write a Python program to find the first non-repeating character in a given string.
text = "swiss"
count_chars = {}
for char in text:
    if char in count_chars:
        count_chars[char] += 1
    else:
        count_chars[char] = 1
#duyet lai chuoi tim tu khong lap
for char in text:
    if count_chars[char] == 1:
        print("Ký tự đầu tiên không lặp lại:", char)
        break
else:
    print("Không có ký tự nào không lặp lại.")


