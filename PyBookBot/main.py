
#from stats import get_num_words
#from stats import get_book_text
#from stats import count_num_char
#from stats import sort_dict
from stats import *
import sys


def main():
    # book1 = "books/frankenstein.txt"
    if (len(sys.argv) < 2 or len(sys.argv) > 2):
        print("Usage: python3 main.py <path_to_book>")
        exit(1)

    book1 = sys.argv[1]

    text = get_book_text(book1)
    # print(text)

    word_count = get_num_words(book1)
    # print(f"Found {word_count} total words")

    char_count = count_num_char(book1)
    # print(char_count)

    sorted_dict = sort_dict(char_count)
    

    print("============ BOOKBOT ============ \n")
    print("Analyzing book found at books/frankenstein.txt...\n")
    print("----------- Word Count ----------\n")
    print(f"Found {word_count} total words\n")
    print("--------- Character Count -------\n")
    print_sort_dict(sorted_dict)
    print("============= END ===============\n")

    

main()