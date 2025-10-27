import sys
from stats import get_nums_words, count_characters, transform_to_list, sorted_characters

def get_text_from_book(file_name):
    with open(file_name) as file:
        return file.read()

def print_summary(file_name, words_count, characters_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_name}...")
    print("----------- Word Count ----------")
    print(f"Found {words_count} total words")
    print("--------- Character Count -------")
    for item in characters_list:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")
    print("============= END ===============")

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        return sys.exit(1)
    else:
        text = get_text_from_book(sys.argv[1])
        words_number = get_nums_words(text)
        characters_dictionary = count_characters(text)
        characters_list = transform_to_list(characters_dictionary)
        sorted_list = sorted_characters(characters_list)
        print_summary(sys.argv[1], words_number, sorted_list)


main()