# 1. Write a Python program to calculate the length of a string.
e = "Hola World"
print(len(e))

# 2. Write a Python program to count the number of characters (character frequency) in a string.
# Sample String : 'google.com'
# Expected Result : {'g': 2, 'o': 3, 'l': 1, 'e': 1, '.': 1, 'c': 1, 'm': 1}
x = input("Chuoi: ")
freq = {}  # tao {} de luu tan suat
# duyet ki tu trong chuoi
for ch in x:
    # neu 'ch' chua co thi lay 0, + them 1
    freq[ch] = freq.get(ch, 0) + 1
    print("tan suat: ")
    print(freq)

# 3. Write a Python program to get a string made of the first 2 and last 2 characters of a given
# string. If the string length is less than 2, return the empty string instead.
# Sample String : 'w3resource'
# Expected Result : 'w3ce'
# Sample String : 'w3'
# Expected Result : 'w3w3'
# Sample String : ' w'
# Expected Result : Empty String

f = input('dien: ')
# do dai cua chuoi voi dieu kien <2
if len(f) < 2:
    result = ""  # rong
else:
    # lay ket qua cuar 2 ki tu dau va cuoi
    result = f[:2] + f[-2:]
print(result)

# 4. Write a Python program to get a string from a given string where all occurrences of its first
# char have been changed to '$', except the first char itself.
# Sample String : 'restart'
# Expected Result : 'resta$t'
# thay thế kí tự bằng $

i = 'restart'
# lay ki tu dau tien
first = i[0]
# thay the tat ca cac ki tu giong first bang $ (tru ki tu dau ra)
result = first + i[1:].replace(first, "$")
print(result)
# 5. Write a Python program to get a single string from two given strings, separated by a space and
# swap the first two characters of each string.
# Sample String : 'abc', 'xyz'
# Expected Result : 'xyc abz'
b = input('chuoi 1: ')
c = input('chuoi 2: ')
# hoan doi ki tu dau
new_b = c[:2] + b[2:]
new_c = b[:2] + c[2:]
# ghep chuoi
result = new_b + " " + new_c
print(result)
# 6. Write a Python program to add 'ing' at the end of a given string (length should be at least 3). If
# the given string already ends with 'ing', add 'ly' instead. If the string length of the given string is
# less than 3, leave it unchanged.
# Sample String : 'abc'
# Expected Result : 'abcing'
# Sample String : 'string'
# Expected Result : 'stringly'
v = input('nhap: ')

if len(f) < 3:
    result = v
elif v[-3:] == "ing":
    result = v + "ly"
else:
    result = v + "ing"
    print(result)

# 7. Write a Python program to find the first appearance of the substrings 'not' and 'poor' in a given
# string. If 'not' follows 'poor', replace the whole 'not'...'poor' substring with 'good'. Return the
# resulting string.
# Sample String : 'The lyrics is not that poor!'
# 'The lyrics is poor!'
# Expected Result : 'The lyrics is good!'
# 'The lyrics is poor!'
s = input("Nhập câu: ")

not_pos = s.find("not")
poor_pos = s.find("poor")

if not_pos != -1 and poor_pos != -1 and not_pos < poor_pos:
    result = s[:not_pos] + "good" + s[poor_pos + 4:]
else:
    result = s

print({result})


# 8. Write a Python function that takes a list of words and return the longest word and the length
# of the longest one.
# Sample Output:
# Longest word: Exercises
# Length of the longest word: 9
def longest_word(words):
    max_word = ""  # lưu từ dài nhất
    max_length = 0  # lưu độ dài lớn nhất

    for word in words:  # duyệt qua từng từ
        if len(word) > max_length:  # so sánh độ dài
            max_length = len(word)
            max_word = word

    return max_word, max_length


# Thử nghiệm
word_list = ["minh", "Exercises", "36"]
word, length = longest_word(word_list)

print("Longest word:", word)
print("Length of the longest word:", length)


# 9. Write a Python program to remove the nth index character from a nonempty string.
def remove_char(m, n):
    return m[n + 1] + m[n + 1:]


# thu nghiem
string = "python"
n = 2  # xoa ki tu tai vi tri so 2(T)
new_string = remove_char(string, n)
print("ban dau:", string)
print("sau khi doi:", n, ":", new_string)


# 10. Write a Python program to change a given string to a newly string where the first and last
# chars have been exchanged.
def change_string(j):


    if len(j) < 2:#neu chuoi co 1 ki tu thi giu nguyen
        return j[-1] + j[1:-1] + j[0]

# thu nghiem
string = "python"

new_string = change_string(string)
print("ban dau:", string)
print("sau khi doi:", new_string)
