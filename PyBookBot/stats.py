
def get_book_text(book):
    with open(book, "r", encoding="utf-8") as f:
        booktext = f.read()

        return(booktext)
    
def get_num_words(book):
    text = get_book_text(book)
    words = text.split()
    count = 0

    for word in words:
        count = count + 1
    
    return (count)

def count_num_char(book):
    text = get_book_text(book)
    my_list = list(text)
    my_dict = {}
    for char in my_list:
        low_char = char.lower()
        if low_char in my_dict:
            my_dict[low_char] += 1
        else: 
            my_dict[low_char] = 1
    return(my_dict)

def get_count(item):
    return item[1]

def sort_dict(dict):
    items = list(dict.items())
    items.sort(reverse=True, key=get_count)
    return(items)

def print_sort_dict(dict):
    for char, count in dict:
        if char.isalpha():
            print(f"{char}: {count}")
