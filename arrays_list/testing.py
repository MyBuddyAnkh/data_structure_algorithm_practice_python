

def bubble_sorter_dictionary(dictonary_input):
    this_input_values = list(dictonary_input.values())
    this_input_keys   = list(dictonary_input.keys())
    current_keylist   = []
    current_valuelist = []
    final = {}
    for i in range(0,len(this_input_values)):
        j = 0
        while j < len(current_valuelist) and this_input_values[i] > current_valuelist[j]:
            j = j + 1

        one = this_input_values[i]
        current_valuelist.insert(j,one)
        two = this_input_keys[i]
        current_keylist.insert(j,two)

    for i in range(0,len(current_keylist)):
        final.update({current_keylist[i] : current_valuelist[i]})

    return final
    # return this_input_values


print(bubble_sorter_dictionary({}))

print(bubble_sorter_dictionary({"a": 5}))

print(bubble_sorter_dictionary({"a": 1, "b": 2, "c": 3, "d": 4}))

print(bubble_sorter_dictionary({"a": 4, "b": 3, "c": 2, "d": 1}))

print(bubble_sorter_dictionary({"apple": 7, "banana": 2, "orange": 5, "grape": 1}))

print(bubble_sorter_dictionary({"a": 3, "b": 1, "c": 3, "d": 2}))

print(bubble_sorter_dictionary({"x": 5, "y": 5, "z": 5}))

print(bubble_sorter_dictionary({"a": -1, "b": -5, "c": 0, "d": 3}))

print(bubble_sorter_dictionary({"a": 10, "b": -2, "c": 7, "d": 0, "e": -8}))

print(bubble_sorter_dictionary({"a": 1000000, "b": 5, "c": 999999, "d": -100000}))



