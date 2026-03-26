def process_numbers(nums):
   
    evens = list(filter(lambda x: x % 2 == 0, nums))
  
    squares = list(map(lambda x: x ** 2, evens))
    
    return squares

print(process_numbers([1, 2, 3, 4, 5, 6]))