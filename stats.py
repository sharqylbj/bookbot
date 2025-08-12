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
    
def sort_key(dict):
    return dict["num"]

def sort_dictionaries(book_letters):
    dict_list = []
    for letter in book_letters:
        dict_list.append({"char": letter, "num": book_letters[letter]})
    dict_list.sort(reverse=True, key=sort_key)
    return dict_list