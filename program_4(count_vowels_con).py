# Write a program to count vowels and consonants in a string.

def vowels_con(text):

    vowels="a,e,i,o,u"

    v_count = 0

    c_count = 0 

    for i in text:

        if i.isalpha():

            if i in vowels:

                v_count+=1

            else:

                c_count+=1

    return "vowels=",v_count,"consonants=",c_count

print(vowels_con("sona"))







