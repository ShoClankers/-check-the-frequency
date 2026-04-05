def count_value_frequency(data_dict, target_value):
    count = 0
    for value in data_dict.values():
        if value == target_value:
            count += 1
    return count


my_dict = {
    "a": 10,
    "b": 20,
    "c": 10,
    "d": 30,
    "e": 10
}

value_to_check = 10
frequency = count_value_frequency(my_dict, value_to_check)

print(f"Value {value_to_check} appears {frequency} times.")