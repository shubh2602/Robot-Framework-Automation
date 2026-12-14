def fourth_largest(l1):
    first = second = third = fourth = float('-inf')

    for num in l1:
        if num > first:
            fourth = third
            third = second
            second = first
            first = num

        elif num > second:
            fourth = third
            third = second
            second = num

        elif num > third:
            fourth = third
            third = num
        
        elif num > fourth:
            fourth = num
    
    return fourth

print(fourth_largest([25,20,30,40,50]))