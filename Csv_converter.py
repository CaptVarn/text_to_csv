import csv

# Change 'input.txt' to the path of your TXT file
with open('crypto_data.txt', 'r') as in_file:
    stripped = (line.strip() for line in in_file)
    lines = (line.split() for line in stripped if line)

    # Change 'output.csv' to your desired output file name
    with open('crypto_data.csv', 'w', newline='') as out_file:
        writer = csv.writer(out_file)
        writer.writerows(lines)
