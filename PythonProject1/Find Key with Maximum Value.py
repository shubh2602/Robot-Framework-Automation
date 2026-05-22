def Find_Key_with_Maximum_Value(dict):
    max_key=""
    max_value=0
    for key in dict:
        if dict[key]>max_value:
            max_value=dict[key]
            max_key=key
    return max_key

print(Find_Key_with_Maximum_Value({
    'rahul':97,
    'amit':91,
    'neha':78
}))