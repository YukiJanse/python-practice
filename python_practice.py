import copy

def main():
    # tuple of dictionaries
    dict_tuple = ({"x": 1}, {"x": 2})
    # expand the tuple and copy it to new
    new_tuple = [*dict_tuple]
    # the value of a dictionary is mutable
    new_tuple[0]["x"] = 999

    print(dict_tuple) # {"x": 999}, {"x": 2}

    # tuple of dictionaries
    dict_tuple = ({"x": 1}, {"x": 2})
    # deep copy the tuple.
    new_tuple = copy.deepcopy(dict_tuple)
    # the references to the values are different
    new_tuple[0]["x"] = 999

    print(dict_tuple) # {"x": 1}, {"x": 2}

    d = {"a": 1, "b": 2}
    # expand the dictionary and copy the values to a new dictionary
    new_dict = {**d}
    new_dict["a"] = 999
    
    print(d) # {"a": 1, "b": 2}

    new_dict2 = d
    new_dict2["a"] = 999

    print(d) # {"a": 999, "b": 2}

if __name__ == "__main__":
    main()