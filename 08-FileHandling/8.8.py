def read_from_file(name):
    with open(name) as file:
        content = file.read()
    return content
file_content =read_from_file("pets.txt")
word_count=file_content.split()
word_count=len(word_count)
print(word_count)