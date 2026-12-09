from my_mod import Operations

num1: int = int(input('Enter your first number: '))
num2: int = int(input('Enter your second number: '))

operations: Operations = Operations(num1, num2)

operations.div()