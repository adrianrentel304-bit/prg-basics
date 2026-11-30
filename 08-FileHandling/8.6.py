def read_from_file(name):
    with open(name, 'r') as file:
        content = file.read()
    return content

file_content = read_from_file('123.txt')

file_lines = file_content.splitlines()
file_lines=sorted(file_lines)
# prints the array
for line in file_lines:
    print(line)