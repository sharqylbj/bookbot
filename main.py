from stats import count_book_words
from stats import count_book_letters

def get_book_text(filepath):
    with open(filepath) as f:
        book_text = f.read()
    return book_text

def main():
    print(f"{count_book_words(get_book_text("./books/frankenstein.txt"))} words found in the document")
    print(f"{count_book_letters(get_book_text("./books/frankenstein.txt"))}")

main()