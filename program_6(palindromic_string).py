def is_palindrome(s):

    s = s.lower()
    
    if s == s[::-1]:

        return "Palindrome"
    
    else:

        return "Not Palindrome"

text = input("Enter a string: ")

print(is_palindrome(text))