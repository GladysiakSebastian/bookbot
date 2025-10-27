def get_nums_words(text):
        words = text.split()
        return len(words)


def count_characters(text):
    characters = {}
    for char in text:
        lowered_char = char.lower()
        if lowered_char in characters:
            characters[lowered_char] += 1
        else:
            characters[lowered_char] = 1
    return characters


def transform_to_list(dict):
    characters_list = []
    for key, value in dict.items():
        characters_list.append(
            {"char": key, "num": value}
        )
    return characters_list

def sort_on(items):
    return items["num"]

def sorted_characters(characters):
    return sorted(characters, key=sort_on, reverse=True)


    


