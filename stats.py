def get_book_text(filepath):
    file_contents = ""
    with open(filepath) as f:
        file_contents = f.read()
    
    return file_contents

def get_book_word_count(filepath):
    book_text = get_book_text(filepath)
    return len(book_text.split())

def get_book_character_count(filepath):
    book_text = get_book_text(filepath)
    character_count = {}
    for c in book_text:
        lowcase_c = c.lower()
        if character_count.get(lowcase_c) == None:
            character_count[c.lower()] = 0
        character_count[c.lower()] += 1
    
    output_list = []

    for key, value in character_count.items():
        output_list.append({"char": key, "num": value})

    return output_list

def sort_on(item):
    return item["num"]

def get_sorted_book_character_count(filepath):
    res = get_book_character_count(filepath)
    res.sort(reverse=True, key=sort_on)
    return res