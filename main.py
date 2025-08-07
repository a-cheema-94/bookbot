import sys
from stats import get_num_words
from stats import count_chars
from stats import get_sorted_dict_list

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents


def main():
    if len(sys.argv) <= 1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:

        book_to_analyze = sys.argv[1]
        full_book_text = get_book_text(f"./{book_to_analyze}")
        total_word_count = get_num_words(full_book_text)
        char_word_count = count_chars(full_book_text)
        sorted_dict_list = get_sorted_dict_list(char_word_count)
        # print(char_word_count)
        # print(sorted_dict_list)

        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {book_to_analyze}...")
        print("----------- Word Count ----------")
        print(f"Found {total_word_count} total words")
        print("--------- Character Count -------")
        for item in sorted_dict_list:
            print(f"{item["char"]}: {item["num"]}")
        print("============= END ===============")
main()