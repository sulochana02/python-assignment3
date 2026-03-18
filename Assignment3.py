#Section 1: Loop Basics (1–10)
#1.
for i in range(1, 51):
    print(i)
#2.
for i in range(2, 101, 2):
    print(i)
 #3.
for i in range(1, 101, 2):
    print(i)   
 #4.
for i in range(1, 11):
    print("7 x", i, "=", 7 * i) 
#5.
total = 0
for i in range(1, 101):
    total += i
print("Sum of numbers from 1 to 100 is:", total)   
#6.
for i in range(50, 0, -1):
    print(i)
#7.
count = 0
for i in range(1, 101):
    if i % 3 == 0:
        count += 1
print("Numbers divisible by 3 from 1 to 100:", count)
#8.
for i in range(1, 11):
    print(f"The square of {i} is {i**2}")
#9.
for i in range(1, 11):
    print(f"The cube of {i} is {i**3}") 
#10.
    n = int(input("Enter a number: "))

for i in range(1, n+1):
    print(i)  


  #Section 2: While Loop (11–15) 
  #11.
i = 1
while i <= 20:
    print(i)
    i += 1 
 #12.
num = int(input("Enter a number: "))
factorial = 1
i = 1

while i <= num:
    factorial *= i
    i += 1

print(f"Factorial of {num} is {factorial}")
#13.
num = int(input("Enter a number: "))
reverse = 0

while num > 0:
    digit = num % 10        
    reverse = reverse * 10 + digit  # Append it to the reversed number
    num = num // 10         # Remove the last digit

print("Reversed number is:", reverse)
#14.
num = 12345
num_digits = len(str(abs(num)))  
print(num_digits)  
#15.
while True:
    user_input = input("Enter something (type 'stop' to quit): ")
    if user_input.lower() == "stop":  # .lower() allows 'STOP', 'Stop', etc.
        print("Stopping the input loop.")
        break
    print(f"You entered: {user_input}")


  #Section 3: Nested Loop (16–20)
   #16.
   # Number of rows
rows = 4

for i in range(1, rows + 1):
    print('*' * i)
 #17.
    rows = 4

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end='')
    print()  # move to next line
#18.
  
for i in range(1, 6):
    
    for j in range(1, 6):
        print(f"{i*j}", end='\t')  
    print()  # Move to the next row 
 #19.
rows = 3
letters = ['A', 'B', 'C']

for i in range(rows):
    for letter in letters:
        print(letter, end=' ')
    print()  # move to next line   
 #20.
counter = 1

for i in range(3):  # 3 rows
    for j in range(3):  # 3 columns
        print(counter, end=' ')
        counter += 1
    print()  # move to next row


#Section 4: String Basics (21–25)
#21.
text = "Hello, World!"
total_chars = len(text)
print("Total characters:", total_chars)
#22.
text = "Hello, World!"
vowels = "aeiouAEIOU"  # include uppercase and lowercase vowels

count = sum(1 for char in text if char in vowels)

print("Total vowels:", count)
#23.
text = "Hello, World!"
vowels = "aeiouAEIOU"

# Count consonants
count = sum(1 for char in text if char.isalpha() and char not in vowels)

print("Total consonants:", count)
#24.
text = "Hello, World!"
reversed_text = ""

# Loop from the last character to the first
for i in range(len(text)-1, -1, -1):
    reversed_text += text[i]

print("Reversed string:", reversed_text)
#25.
text = "madam"
reversed_text = ""

# Reverse the string using a loop
for i in range(len(text)-1, -1, -1):
    reversed_text += text[i]

# Check if original string is equal to reversed string
if text == reversed_text:
    print(f"'{text}' is a palindrome")
else:
    print(f"'{text}' is not a palindrome")
 #26.
text = "madam"
reversed_text = ""

# Reverse the string using a loop
for i in range(len(text)-1, -1, -1):
    reversed_text += text[i]

# Check if original string is equal to reversed string
if text == reversed_text:
    print(f"'{text}' is a palindrome")
else:
    print(f"'{text}' is not a palindrome")   
#27.
text = "Hello, world!"
# Get last 3 characters
last_three = text[-3:]
print(last_three)
#28.
text = "Hello, world!"
# Reverse the string
reversed_text = text[::-1]
print(reversed_text)
#29.
text = "Hello, world!"
# Get every 2nd character
every_second = text[::2]
print(every_second)
#30.
text = "Hello, world!"
# Remove first and last characters
trimmed = text[1:-1]
print(trimmed)


#Section 6: List Basics (31–35)
#31.
# Create a list of 5 numbers
numbers = [10, 20, 30, 40, 50]
total = sum(numbers)
print(total)
 #32.
 # Create a list of numbers
numbers = [10, 20, 30, 40, 50]
maximum = max(numbers)
print(maximum)
#33.
# Create a list of numbers
numbers = [10, 20, 30, 40, 50]
minimum = min(numbers)
print(minimum)
#34.
numbers = [10, 20, 30, 40, 50]
total_elements = len(numbers)
print(total_elements)
#35.
numbers = [10, 20, 30, 40, 50]
if 30 in numbers:
    print("Element exists")
else:
    print("Element not found")

    
# Section 7: List Operations (36–40)
#36.
# Create an empty list
numbers = []

# Add 3 elements using append()
numbers.append(10)
numbers.append(20)
numbers.append(30)
print(numbers)
#37.
numbers = [10, 20, 30, 40]
numbers.insert(2, 25)
print(numbers)
#38.
numbers = [1, 2, 3, 2, 4]
numbers.remove(2)
print(numbers)
#39.
numbers = [1, 2, 3, 4, 5]
reversed_list = numbers[::-1]
print(reversed_list)
#40.
numbers = [5, 2, 9, 1, 3]
sorted_list = sorted(numbers)
print(sorted_list)
