import csv, random

def display_banner(banner_phrase, symbol, length):
    print(symbol * length)
    print(banner_phrase)
    print(symbol * length)

def text_to_list(lines_list, text_content):
    while True:
        line = text_content.readline()
        if not line:
            break
        lines_list.append(line.strip())

def lines_to_lower_and_upper(lines, uppercase_threshold):
    for i, j in enumerate(lines):
        if(len(j) <= uppercase_threshold):
            lines[i] = j.upper()
        else:
            lines[i] = j.lower()
    
def omit_random_line(lines):
    index_margin = 1
    random_index = random.randint(len(lines)-len(lines), len(lines)-index_margin)
    for i, j in enumerate(lines):
        if(random_index == i):
            lines[i] = ""

def write_new_file(new_file, lines):
    with open(new_file, "w") as f:
        for i, j in enumerate(lines):
            if lines[i] == lines[-1]:
                f.write(j)
            else:
                f.write(j + "\n")

def main():
    banner_text_one = "Original Text"
    banner_text_two = "Altered Text"
    banner_symbol = "-"
    banner_symbol_length = 40
    uppercase_threshold = 20
    lines = []
    new_file = "modified_file.txt"

    #Setup the text file
    text_file = "ateam_Original.txt"
    accessMode = "r"
    text_content = open(text_file, accessMode)

    #Display original text
    display_banner(banner_text_one, banner_symbol, banner_symbol_length)
    print(text_content.read())
    text_content = open(text_file, accessMode)

    #Divide text line-by-line as a list
    text_to_list(lines, text_content)

    #Upper lines    
    lines_to_lower_and_upper(lines, uppercase_threshold)

    #Remove line
    omit_random_line(lines)

    #Display altered text
    print()
    display_banner(banner_text_two, banner_symbol, banner_symbol_length)
    for i, j in enumerate(lines):
        i += 1
        print(f"{i}: {j}")
        i -= 1

    #Write to new file
    print()
    write_new_file(new_file, lines)
    #with open(new_file) as f:
        #print(f.read())

    




main()