def remove_duplicates(numbers): 
    result = [] 
    for num in numbers: 
        if num not in result: 
            result.append(num) 
    return result 
numbers = [4, 2, 4, 5, 2, 3, 5, 1] 
print(remove_duplicates(numbers))