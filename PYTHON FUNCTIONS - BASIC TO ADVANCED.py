# ========================================================
#         PYTHON FUNCTIONS - BASIC TO ADVANCED
# ========================================================

# This program demonstrates:
# 1. Simple Function
# 2. Function with Parameters
# 3. Function with Return Value
# 4. Default Arguments
# 5. Keyword Arguments
# 6. Arbitrary Arguments (*args)
# 7. Keyword Arbitrary Arguments (**kwargs)
# 8. Recursive Function
# 9. Lambda Function
# 10. Nested Functions
# 11. Real-world Examples

# ========================================================


# ========================================================
#               SIMPLE FUNCTION
# ========================================================

def welcome():

    print("Welcome to Python Functions")

welcome()


# ========================================================
#           FUNCTION WITH PARAMETERS
# ========================================================

def student(name, age):

    print("\nStudent Name:", name)
    print("Student Age:", age)

student("Mohammed Zahid", 21)


# ========================================================
#           FUNCTION WITH RETURN VALUE
# ========================================================

def add(a, b):

    return a + b

result = add(10, 20)

print("\nAddition:", result)


# ========================================================
#               DEFAULT ARGUMENTS
# ========================================================

def greet(name="Guest"):

    print("\nHello", name)

greet()
greet("Zahid")


# ========================================================
#               KEYWORD ARGUMENTS
# ========================================================

def employee(name, salary):

    print("\nName:", name)
    print("Salary:", salary)

employee(salary=50000, name="Zahid")


# ========================================================
#                   *ARGS
# ========================================================

# Accepts multiple values

def total_marks(*marks):

    print("\nMarks:", marks)

    print("Total:", sum(marks))

total_marks(80, 90, 75, 88)


# ========================================================
#                   **KWARGS
# ========================================================

# Accepts key-value pairs

def student_info(**data):

    print("\nStudent Information")

    for key, value in data.items():

        print(key, ":", value)

student_info(
    Name="Zahid",
    Age=21,
    Course="BCA"
)


# ========================================================
#               RECURSIVE FUNCTION
# ========================================================

# Function calling itself

def factorial(n):

    if n == 1:

        return 1

    return n * factorial(n - 1)

print("\nFactorial:", factorial(5))


# ========================================================
#               LAMBDA FUNCTION
# ========================================================

# Anonymous Function

square = lambda x: x * x

print("\nSquare:", square(5))


# ========================================================
#               NESTED FUNCTION
# ========================================================

def outer():

    print("\nOuter Function")

    def inner():

        print("Inner Function")

    inner()

outer()


# ========================================================
#               FUNCTION RETURNING
#               MULTIPLE VALUES
# ========================================================

def calculation(a, b):

    return a + b, a - b, a * b

add1, sub1, mul1 = calculation(10, 5)

print("\nAddition:", add1)
print("Subtraction:", sub1)
print("Multiplication:", mul1)


# ========================================================
#               REAL WORLD EXAMPLE
#           STUDENT PERCENTAGE
# ========================================================

def calculate_percentage(obtained, total):

    percentage = (obtained / total) * 100

    return percentage

per = calculate_percentage(550, 625)

print("\nPercentage:", round(per, 2), "%")


# ========================================================
#               REAL WORLD EXAMPLE
#               GRADE CALCULATOR
# ========================================================

def grade_calculator(percentage):

    if percentage >= 90:
        return "A+"

    elif percentage >= 75:
        return "A"

    elif percentage >= 60:
        return "B"

    elif percentage >= 35:
        return "Pass"

    else:
        return "Fail"

print("Grade:", grade_calculator(per))


# ========================================================
#               MAP FUNCTION
# ========================================================

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x*x, numbers))

print("\nSquares:", squares)


# ========================================================
#               FILTER FUNCTION
# ========================================================

even_numbers = list(
    filter(lambda x: x % 2 == 0, numbers)
)

print("Even Numbers:", even_numbers)


# ========================================================
#               FUNCTION DECORATOR
# ========================================================

def decorator(func):

    def wrapper():

        print("\nBefore Function")

        func()

        print("After Function")

    return wrapper

@decorator
def message():

    print("Hello Python")

message()


# ========================================================
#               GENERATOR FUNCTION
# ========================================================

def count_numbers():

    for i in range(1, 6):

        yield i

print("\nGenerator Output")

for num in count_numbers():

    print(num)


# ========================================================
#                   PROGRAM END
# ========================================================

# Types of Functions:
#
# 1. Built-in Functions
# 2. User-defined Functions
# 3. Lambda Functions
# 4. Recursive Functions
# 5. Generator Functions
#
# Important Concepts:
#
# - Parameters
# - Arguments
# - Return Values
# - *args
# - **kwargs
# - Decorators
# - Generators
#
# ========================================================