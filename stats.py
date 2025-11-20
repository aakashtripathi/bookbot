def get_word_count(contents):
    words = len(contents.split())
    return words

def get_char_count(text):
    chars = {}
    text = text.lower()  

    for ch in text:
        if ch in chars:
            chars[ch] += 1
        else:
            chars[ch] = 1

    return chars

def sort_on(item):
    return item["num"]

def char_sort(char_count):
    items_list = []
    for ch, count in char_count.items():
        items_list.append({"char": ch, "num": count})
    
    items_list.sort(reverse=True,key=sort_on)

    return items_list
