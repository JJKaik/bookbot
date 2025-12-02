import sys
from stats import text_word_counter
from stats import character_counter
from stats import sorted_list

def get_book_text():
    file_contents = ""
    with open(book_path) as f:
        file_contents = f.read()
    return file_contents

def main():
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {text_word_counter(get_book_text())} total words")
    print("--------- Character Count -------")
    sorted_list(character_counter(get_book_text()))

if len(sys.argv) == 2:
    book_path = sys.argv[1]
    main()
else:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)