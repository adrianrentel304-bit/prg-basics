###
# Reads from file, line by line
#
with open('123.txt', 'r') as file:
    i=0
    for line in file:
        
        print(f'{i+1}. {line.strip()}')
        i=i+1