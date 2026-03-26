#  write a program to find largest element in a list

def largest(listt):

    if not listt:

        return "list is empty"
    
    if len(listt)==1:

        return listt[0]
    
    largest=listt[0]

    for i in listt:

        if i > largest:

            largest=i

    return largest

print(largest([23,100,2,3,30]))





    