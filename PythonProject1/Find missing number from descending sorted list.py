def Find_missing_number_from_descending_sorted_list(lst):
    for i in range(len(lst)-1):
        current_ele = lst[i]
        next_ele = lst[i+1]
        if current_ele - next_ele != 1:
            missing = current_ele - 1
            return missing
    return "no missing number"

print(Find_missing_number_from_descending_sorted_list([10,9,8,7,6,4,3]))