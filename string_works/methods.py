#capitalize=gives first character uppercase
company_name=str("luminar")
print(company_name.capitalize())

# casefold=gives all characters to lowercase
company_name="LUMINAR"
print(company_name.casefold())


student_name="qwerty"
print(student_name.casefold())

print(student_name)

"""
def isdigit() return true if string object is a digit else return false
def isalpha() return true if string object is an alphabet else return false
def isalnum() return true if string object is both digit and alphabet else return false

"""

text="123"
print(text.isdigit())

text="qwerty"
print(text.isalpha())

text="123hai"
print(text.isalnum())

"""
def index(substr) return index position of first occurance of substr
def find(substr,start,end) return index position of first occurance of substr if sub
def rfind(substr)

"""
#           1            2          3          4 
text="python programming python programming is simple"
     #0123456789012345678901234567890123456789012345

print(text.index("le"))

print(text.find("no"))#-1

print(text.find("on",19,26))#23

print(text.find("ing"))#15

print(text.rfind("ing"))#34

"""
str.strip()
str.lstrip()
str.rstrip()

"""

word="#friedrice#"
print(word.strip("#"))

data="$status code 401"
print(data.lstrip("$"))

data="status code 401$"
print(data.rstrip("$"))

"""
def.split

"""

text="python is a dynamically typed language"

words=text.split(" ")

print(words)