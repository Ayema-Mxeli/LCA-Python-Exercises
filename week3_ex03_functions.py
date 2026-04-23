
# Question 1: Basic Function Definition and Calling
def greet():
    print("Hello, World!")
greet()
# Question 2: Function with Parameters

def personalized_greeting(name):  print("Hello,", name)

personalized_greeting("Ayema") 

# Question 3: Function with Return Value

def square(number): return number * number
result = square(5) 
print("Square:", result)

# Question 4: Function with Multiple Parameters and Return Value
def rectangle_area(length, width):
    return length * width
area = rectangle_area(4, 5)
print("Rectangle area:", area)

# Question 5: Using a Function as an Argument
def apply_operation(func, number):
    return func(number)
def double(number): return number * 2
# Using double
print("Double:", apply_operation(double, 7))
# Using square
print("Square using apply_operation:", apply_operation(square, 3))