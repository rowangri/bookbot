import sys
from stats import word_return, char_return, sort_char

def get_book_text(path):
    with open(path) as f:
        return f.read()

def main():

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    filepath = sys.argv[1]

    book_text = get_book_text(filepath)
    total_words = word_return(book_text)

    print("============ BOOKBOT ============""\nAnalyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------""\nFound",total_words,"total words")
    print("--------- Character Count -------")
    characters = char_return(book_text)
    sorted_characters = sort_char(characters)

    for item in sorted_characters:
        char = item["char"]
        num = item["num"]

        if char.isalpha():
            print(f"{char}: {num}")

    print("============= END ===============")

if __name__ == "__main__":
    main()