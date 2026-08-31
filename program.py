# 1) Python program to display
print("Hello World.")
print("This is Python.")

# 2) Python program to work with data types
# Integer
a = 10
print("Integer:", a, "Type:", type(a))
# Float
b = 3.14
print("Float:", b, "Type:", type(b))
# Complex
c = 2 + 3j
print("Complex:", c, "Type:", type(c))
# Boolean
d = True
print("Boolean:", d, "Type:", type(d))
# String
e = "Hello Python"
print("String:", e, "Type:", type(e))

# (3) Built-in Functions
a = 10
print("ID of a:", id(a))
print("Type of a:", type(a))
print("Range from 0 to 4:", list(range(5)))

# (4) Type Conversion
x = "100"
y = int(x)
print("Converted to int:", y)
print("Converted to float:", float(x))
print("Converted to string:", str(y))

# (5) Operators in Python
a = 10
b = 3
print("Addition:", a + b)
print("Is a > b?", a > b)
a += 5
print("After += :", a)
print("Logical AND:", True and False)
print("Bitwise AND:", a & b)
max_value = a if a > b else b
print("Max value:", max_value)

# (6) Input & Print
name = input("Enter your name: ")
print("Welcome", name)
print("Python", "is", "fun", sep="-", end="!")
print("\n")
age = 20
print(f"{name} is {age} years old.")

# (7) Conditional Statements
num = int(input("Enter a number: "))
if num > 0:
 print("Positive")
elif num == 0:
 print("Zero")
else:
 print("Negative")

# (8) Iterative Statements
i = 1
while i <= 5:
 print(i)
 i += 1
for i in range(5):
 print("Iteration", i)

# (9) Control Transfer
for i in range(5):
 if i == 2:
     continue
 if i == 4:
     break
 print(i)
else:
 pass

# (10) String Indexing and Slicing
s = "Python"
print("First char:", s[0])
print("Last char:", s[-1])
print("First 3 chars:", s[:3])

# (11) File Read and Write
with open("test.txt", "w") as f:
 f.write("Hello Students!")
with open("test.txt", "r") as f:
 content = f.read()
 print("File content:", content)

# (12) Copy File Content
with open("source.txt", "r") as src, open("copy.txt", "w") as dst:
 dst.write(src.read())

# (13) Frequency of Characters

text = "banana"
freq = {}
for char in text:
 freq[char] = freq.get(char, 0) + 1
print(freq)

# (14) Print Each Line
with open("test.txt", "r") as file:
 for line in file:
    print(line.strip())

# (15) Count Characters, Words, Lines
with open("test.txt", "r") as file:
 text = file.read()
chars = len(text)
words = len(text.split())
lines = len(text.splitlines())
print("Characters:", chars)
print("Words:", words)
print("Lines:", lines)
# (16) Python program to create list objects in
    # different ways
# Empty list
list1 = []
# List with values
list2 = [1, 2, 3, 4, 5]
# List using list() function
list3 = list("hello")
# List using range
list4 = list(range(1, 6))
print("Empty List:", list1)
print("List with values:", list2)
print("List from string:", list3)
print("List using range:", list4)

# (17) Python program demonstrating list
# functions/methods
lst = [10, 20, 30, 40]
print("Original List:", lst)
print("Length:", len(lst))
print("Count of 20:", lst.count(20))
print("Index of 30:", lst.index(30))
lst.append(50)
print("After append(50):", lst)
lst.insert(2, 25)
print("After insert at index 2:", lst)
lst.extend([60, 70])
print("After extend:", lst)
lst.remove(25)
print("After remove 25:", lst)
lst.pop()
print("After pop():", lst)
lst.reverse()
print("After reverse():", lst)
lst.sort()
print("After sort():", lst)
copy_list = lst.copy()
print("Copied List:", copy_list)
lst.clear()
print("After clear():", lst)

# (18) Python program to create tuple objects in
# different ways
# Empty tuple
t1 = ()
# Tuple with values
t2 = (1, 2, 3)
# Tuple from list
t3 = tuple([4, 5, 6])
# Tuple with mixed data types
t4 = (10, "hello", 3.14)
print("Empty tuple:", t1)
print("Tuple with values:", t2)
print("Tuple from list:", t3)
print("Mixed tuple:", t4)

# (19) Python programs to print patterns
# 
for i in range(1, 6):
 print(str(i) * i)

for i in range(1, 6):
 for j in range(65, 65+i):
    print(chr(j), end=" ")
 print()

for i in range(5, 0, -1):
 print("*" * i)

# (20) Python program demonstrating tuple
# functions/methods
t = (5, 3, 8, 6, 3)
print("Tuple:", t)
print("Length:", len(t))
print("Count of 3:", t.count(3))
print("Index of 8:", t.index(8))
print("Sorted:", sorted(t))
print("Min:", min(t))
print("Max:", max(t))
# Python does not have cmp(), so we use comparison operators
t2 = (5, 3, 8)
print("Comparison with (5, 3, 8):", t == t2)
print("Reversed:", tuple(reversed(t)))
# (21) Create Set Objects in Different Ways
# Empty set
set1 = set()
# Set with values
set2 = {1, 2, 3, 4}
# Set from list
set3 = set([5, 6, 7])
# Set with mixed types
set4 = {1, "Python", 3.14}
print("Empty set:", set1)
print("Set with values:", set2)
print("Set from list:", set3)
print("Mixed set:", set4)

# (22) Set Functions/Methods Example
s = {10, 20, 30}
print("Original set:", s)
s.add(40)
print("After add(40):", s)
s.update([50, 60])
print("After update([50, 60]):", s)
s2 = s.copy()
print("Copied set:", s2)
s.pop()
print("After pop():", s)
s.discard(20)
print("After discard(20):", s)
s.remove(30)
print("After remove(30):", s)
s.clear()
print("After clear():", s)
# Set operations
a = {1, 2, 3}
b = {3, 4, 5}
print("Set A:", a)
print("Set B:", b)
print("Union:", a.union(b))
print("Intersection:", a.intersection(b))
print("Difference:", a.difference(b))

# (23) Create Dictionary Objects in Different Ways
# Empty dictionary
dict1 = {}
# Dictionary with values
dict2 = {'name': 'Alice', 'age': 25}
# Dictionary using dict() constructor
dict3 = dict([('x', 1), ('y', 2)])
# Dictionary with mixed keys
dict4 = {1: 'One', 'Two': 2}
print("Empty dictionary:", dict1)
print("With values:", dict2)
print("Using dict():", dict3)
print("Mixed keys:", dict4)

# (24) Dictionary Functions/Methods Example
d = {'name': 'Bob', 'age': 22, 'city': 'Rajkot'}
print("Original dictionary:", d)
print("Length:", len(d))
print("Get 'age':", d.get('age'))
d.update({'gender': 'Male'})
print("After update:", d)
d.pop('city')
print("After pop('city'):", d)
d['country'] = 'India'
print("After adding key 'country':", d)
print("Keys:", d.keys())
print("Values:", d.values())
print("Items:", d.items())
d2 = d.copy()
print("Copied dictionary:", d2)
d.clear()
print("After clear:", d)
