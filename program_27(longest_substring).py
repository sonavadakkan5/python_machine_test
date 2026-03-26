def longest_substring(s):

    char_set = set()

    left = 0

    max_length = 0

    for right in range(len(s)):

        while s[right] in char_set:

            char_set.remove(s[left])

            left += 1
        
        char_set.add(s[right])

        max_length = max(max_length, right - left + 1)

    return max_length

print(longest_substring("abcabcbb")) 

print(longest_substring("bbbbb")) 
    
print(longest_substring("pwwkew"))    



























# class Longest:

#     def solution(self,w1):

#         left_p=0

#         set1=set()

#         maximum=0

#         for right in range(len(w1)):

#             while w1[right] in set1:

#                 set1.remove(w1[left_p])

#                 left_p+=1

#             set1.add(w1[right])

#             maximum=max(maximum,left_p-right+1)

#         print(maximum)

# longest_instance=Longest()

# longest_instance.solution("cccc")



