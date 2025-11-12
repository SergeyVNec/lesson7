def max_number(num1, num2):
    """
        Return the largest number of two numbers.

        Parameters
        
        num1 - int: first number\n
        num2 - int: second number
    """
    max = num1 if num1 > num2 else num2
    return max
print(max_number(2,3))
print(max_number.__doc__)