def add(a, b):
    return a + b

def subtract(a, b):
    return a - b        

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b    

print(add_result = add(10, 5))
print(subtract_result = subtract(10, 5)       )
print(multiply_result = multiply(10, 5))
print(divide_result = divide(10, 5))

def power(a, b):
    return a ** b   