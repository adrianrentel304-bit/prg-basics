seven_wonders = [
    "Great Wall of China",
    "Petra",
    "Christ the Redeemer",
    "Machu Picchu",
    "Chichen Itza",
    "Roman Colosseum",
    "Taj Mahal"
]

# Name of the file to write to
file_name = 'seven_wonders.txt'
seven_wonders=sorted(seven_wonders)
#
with open(file_name, 'w') as file:
    for item in seven_wonders:
            file.write(f"{item}\n")

