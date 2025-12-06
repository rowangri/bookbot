def word_return(book_text):
    if book_text.strip() == "":
        return 0
    
    words = book_text.split()

    return len(words)

def char_return(book_text):
    if book_text.strip() == "":
        return 0
    
    chars = book_text.lower()
    char_count = {}

    for char in chars:
        if char not in char_count:
            char_count[char] = 0
        char_count[char] += 1
    
    return char_count

def sort_char(char_dict):
    items = [{"char": c, "num": n} for c, n in char_dict.items()]
    
    def sort_key(item):
        return item["num"]

    items.sort(key=sort_key, reverse=True)

    return items
