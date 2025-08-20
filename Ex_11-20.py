# 11. Write a Python program to remove characters that have odd index values in a given string.
def remove_odd_index(a):
    result = ""
    for b in range(len(a)):
        if b % 2 == 0:  # chỉ giữ ký tự ở vị trí chẵn
            result += a[b]
    return result

string = "Python"
new_string = remove_odd_index(string)

print("Original string:", string)
print("After removing odd index chars:", new_string)

# 12. Write a Python program to count the occurrences of each word in a given sentence.
sentence = input("Enter the sentence: ")
# tach cau thanh danh sach
words = sentence.split()
# tao dict de luu
word_count = {}
for word in words:
    # chuyen ve chu thuong
    word = word.lower()
    # loai bo dau neu co
word = word.strip('.,?!:;"()')
# dem so lan xuat hien
if word in word_count:
    word_count[word] += 1
else:
    word_count[word] = 1
print("so lan xuat hien:")
for w, count in word_count.items():
    print(f"'{w}': {count}")

# 13. Write a Python script that takes input from the user and displays that input back in upper
# and lower cases.
text = input("Enter the text: ")
upper_text = text.upper()
lower_text = text.lower()
print(upper_text)
print(lower_text)
# 14. Write a Python program that accepts a comma-separated sequence of words as input and
# prints the distinct words in sorted form (alphanumerically).
# Sample Words : red, white, black, red, green, black
# Expected Result : black, green, red, white,red
# Nhập chuỗi từ bàn phím
words = input("Nhập các từ, cách nhau bằng dấu phẩy: ")

# Tách các từ và loại bỏ khoảng trắng dư thừa
word_list = [word.strip() for word in words.split(',')]

# Loại bỏ từ trùng lặp bằng set và sắp xếp
unique_words = sorted(set(word_list))

# Ghép các từ thành chuỗi mới
result = ', '.join(unique_words)

# In kết quả
print("Các từ phân biệt theo thứ tự alphabet:", result)


# 15. Write a Python function to create an HTML string with tags around the word(s).
# Sample function and result :
# add_tags('i', 'Python') -> '<i>Python</i>'
# add_tags('b', 'Python Tutorial') -> '<b>Python Tutorial </b>'
def add_tags(tag, word):
    # Ghép chuỗi dùng toán tử +
    return '<' + tag + '>' + word + '</' + tag + '>'

print(add_tags('i', 'Python'))
print(add_tags('b', 'Python Tutorial'))

# 16. Write a Python function to insert a string in the middle of a string.
# Sample function and result :
# insert_sting_middle('[[]]<<>>', ' Python') -> [[Python]]
# insert_sting_middle('{{}}', 'PHP') -> {{PHP}}
def insert_string_middle(container, word):
    # Tìm vị trí giữa của container
    middle = len(container) // 2

    # Cắt container thành hai phần
    first_part = container[:middle]
    second_part = container[middle:]

    # Nối chuỗi: phần đầu + từ cần chèn + phần sau
    return first_part + word + second_part

print(insert_string_middle('[[]]', 'Python'))
print(insert_string_middle('{{}}', 'PHP'))

# 17. Write a Python function to get a string made of 4 copies of the last two characters of a
# specified string (length must be at least 2).
# Sample function and result :
# insert_end('Python') -> onononon
# insert_end('Exercises') -> eseseses
def insert_end(s):
    # Kiểm tra độ dài chuỗi
    if len(s) < 2:
        return "Chuỗi phải có ít nhất 2 ký tự!"
    # Lấy 2 ký tự cuối
    last_two = s[-2:]
    # Lặp lại 4 lần và trả về kết quả
    return last_two * 4

print(insert_end("Python"))
print(insert_end("Exercises"))
# 18. Write a Python function to get a string made of the first three characters of a specified string.
# If the length of the string is less than 3, return the original string.
# Sample function and result :
# first_three('ipy') -> ipy
# first_three(' python') -> pyt
def first_three(s):
    # Nếu chuỗi ngắn hơn 3 ký tự, trả về chính nó
    if len(s) < 3:
        return s
    else:
        # Lấy 3 ký tự đầu tiên bằng slicing
        return s[:3]

print(first_three("ipy"))
print(first_three("python"))

# 19. Write a Python program to get the last part of a string before a specified character.
# https://www.w3resource.com/python-exercises
# https://www.w3resource.com/python
str1 = 'https://www.w3resource.com/python-exercises/string'

# Lấy phần trước dấu '/' cuối cùng
result1 = str1.rsplit('/', 1)[0]
print(result1)

# Lấy phần trước dấu '-' cuối cùng
result2 = str1.rsplit('-', 1)[0]
print(result2)

# 20. Write a Python function to reverse a string if its length is a multiple of 4.
def reverse_if_multiple_of_4(s):
   #Kiem tra xem cos chia het cho 4 khong
    if len(s) % 4 == 0:
        return s[::-1] #dao nguoc chuoi
    else:
        return s  #giu nguyen neu khong chia het

print(reverse_if_multiple_of_4("abcd"))
print(reverse_if_multiple_of_4("abcdef"))
print(reverse_if_multiple_of_4("python"))
print(reverse_if_multiple_of_4("code"))