
# ==========================================
# Python Fundamentals
# Basic Python Programming Problems
# ==========================================


# 1. Check whether a number is Even or Odd

print("\n1. EVEN OR ODD")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")


# 2. Find the Factorial of a Number

print("\n2. FACTORIAL")

num = int(input("Enter a number: "))
factorial = 1

if num < 0:
    print("Factorial is not defined for negative numbers.")
else:
    for i in range(1, num + 1):
        factorial = factorial * i

    print("Factorial of", num, "is:", factorial)


# 3. Reverse a Number

print("\n3. REVERSE A NUMBER")

num = int(input("Enter a number: "))
reverse = 0
temp = abs(num)

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp = temp // 10

if num < 0:
    reverse = -reverse

print("Reversed number:", reverse)


# 4. Check whether a Number is Prime

print("\n4. PRIME NUMBER")

num = int(input("Enter a number: "))

if num <= 1:
    print(num, "is not a Prime Number")
else:
    is_prime = True

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(num, "is a Prime Number")
    else:
        print(num, "is not a Prime Number")


# 5. Check whether a String is Palindrome

print("\n5. PALINDROME STRING")

text = input("Enter a string: ")

if text == text[::-1]:
    print(text, "is a Palindrome")
else:
    print(text, "is not a Palindrome")


# 6. Find the Sum of List Elements

print("\n6. SUM OF LIST ELEMENTS")

numbers = [10, 20, 30, 40, 50]

total = 0

for num in numbers:
    total = total + num

print("List:", numbers)
print("Sum of list elements:", total)


# 7. Count Vowels in a String

print("\n7. COUNT VOWELS")

text = input("Enter a string: ")

vowels = "aeiouAEIOU"
count = 0

for char in text:
    if char in vowels:
        count = count + 1

print("Number of vowels:", count)


# ==========================================
# End of Python Fundamentals Practice
# ==========================================
