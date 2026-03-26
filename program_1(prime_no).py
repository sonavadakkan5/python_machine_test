# write a program to check whether a number is prime

def prime_no(num):

    if num<=1:

        return "not prime"
    
    for i in range(2,int(num**0.5)+1):

        if num%i==0:

            return "not prime"
        
    return "prime"

print(prime_no(2))
print(prime_no(30))


