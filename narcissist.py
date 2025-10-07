# 19. Write a program that will take user input of (4 digits number) and
#  check whether the number is narcissist number or not.


#  18. Write a program that will check whether the number is armstrong
#  number or not

num = int(input("Enter a number: "))
if len(str(num)) != 4:
       print("Please enter exactly 4-digit number.")
       exit()
    
num_digits = len(str(num))

Narcissit_sum = sum(int(digit)** num_digits for digit in str(num))

if Narcissit_sum == num:
    print(f"{num} is an Narcissit number.")
else:
    print(f"{num} is not an Narcissit number.")
    


#  BY using function

def is_narcissist(num):
    # Ensure it's a 4-digit number
    if len(str(num)) != 4:
        return False
    
    num_digits = 4  # since we're restricting to 4-digit numbers
    original_num = num
    temp = num
    narcissist_sum = 0

    while temp > 0:
        digit = temp % 10
        narcissist_sum += digit ** num_digits
        temp //= 10

    return narcissist_sum == original_num


# Get input from user
number = int(input("Enter a 4-digit number: "))
if is_narcissist(number):
    print(f"{number} is a Narcissist number.")
else:
    print(f"{number} is not a Narcissist number.")
