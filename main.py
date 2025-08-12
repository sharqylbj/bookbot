from stats import count_book_words
from stats import count_book_letters
from stats import sort_dictionaries
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        book_text = f.read()
    return book_text

def print_report(filepath):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {count_book_words(get_book_text(filepath))} total words")
    print("--------- Character Count -------")
    
    for letter in sort_dictionaries(count_book_letters(get_book_text(filepath))):
        if letter["char"].isalpha():
            print(f"{letter["char"]}: {letter["num"]}")
    print("============= END ===============")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        print_report(sys.argv[1])
    
main()