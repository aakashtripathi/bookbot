import sys
from stats import get_word_count,get_char_count,char_sort
def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents


def main():
    
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    
    filepath = sys.argv[1]
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")

    content = get_book_text(filepath)

    # word count
    num_words = get_word_count(content)
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")

    # character count
    char_count = get_char_count(content)
    sorted_chars = char_sort(char_count)

    print("--------- Character Count -------")
    for item in sorted_chars:
        if item['char'].isalpha():
            print(f"{item['char']}: {item['num']}")
        

    print("============= END ===============")


main()