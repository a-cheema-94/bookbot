def get_num_words(text):
    
    num_words = len(text.split())
    return num_words

def count_chars(text):
    word_count_cache = {}
    for char in text:
        if char.lower() in word_count_cache:
            word_count_cache[char.lower()] += 1
        else:
            word_count_cache[char.lower()] = 1
    return word_count_cache

def sort_on(input_dict):
    return input_dict["num"]

def get_sorted_dict_list(input_dict):
    dict_list = []
    for key in input_dict:
        if key.isalpha():
            dict_list.append({ "char": key, "num": input_dict[key] })
    dict_list.sort(reverse=True, key=sort_on)
    return dict_list