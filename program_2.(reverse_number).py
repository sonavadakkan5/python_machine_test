# write a program to reverse a number

def reverse_number(num):

    reverse = 0

    while num > 0 :

        last_digit = num % 10

        reverse = reverse * 10 + last_digit

        num = num // 10

    return reverse

print(reverse_number(-1234))