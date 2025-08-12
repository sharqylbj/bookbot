def count_book_words(book_text):
    words = book_text.split()
    return len(words)

def count_book_letters(book_text):
    book_letters = {}

    for char in book_text:
        char = char.lower()
        if char not in book_letters:
            book_letters[char] = 1
        else:
            book_letters[char] += 1
    return book_letters
    