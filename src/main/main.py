# Title: Note Building Project.
# Description: Tool that helps the user take and store notes.
# Authors: Manuel G, Carlos G, Mason H, Christian L, Elijah M, Jacobi T.

# This will be our main python script.

# Needed for naming the notes files
from datetime import datetime
# Needed for finding note files and analyzing notes (Christian)
import os
import socket
import sys
from collections import Counter



        

def browse_notes(filename='notes.txt'):
    """ Retrieves and displays all saved notes so the user can select and read a previous note. 
    Author: Manuel Gaerlan"""
    try:
        with open(filename,"r", encoding = "utf-8") as file:
            data = []
            lines = file.readlines()

        # 1. Parse the lines into note items
        # Assume each note is separated by blanks or delimiters
        current_note = []
        for line in lines:
            # Strip whitespace from the line
            clean_line = line.strip()

            # If we encounter a delimiter or blank
            if clean_line == '---' or (not clean_line and current_note):
                if current_note:
                    items = {
                        # First line acts as the title
                        "title": current_note[0], 
                        "body": "\n".join(current_note[1:])
                    }
                    data.append(items)
                    current_note = []
            elif clean_line and clean_line != '---':
                current_note.append(clean_line)

        # Catch the last note if the file doesn't end with a delimiter
        if current_note:
            
            items = {
                "title": current_note[0],
                "body": "\n".join(current_note[1:])
            }
            data.append(items)

        # 2. Check if we found any notes
        if not data:
            print("There are no notes found in the file.")
            return data

        #3. Display notes to user
        print("\n--=SAVED NOTES=--")
        for index, items in enumerate(data, start=1):
            print(f"[{index}] {items['title']}")
        print ("[0] Exit")

        # 4. User selection
        while True:
            try:
                choice = int(input("\nEnter the number of the note that you want to read (Select [0] to Exit):"))
                if choice == 0:
                    print("Exiting.")
                    return data
                elif 1 <= choice <= len(data):
                    selected_note = data[choice -1 ]
                    print(f"\nREADING NOTE: \n-=={selected_note['title']} ==-\n")
                    print(selected_note['body'])
                    print("-" * 43)                 
                else:
                    print(f"\nInvalid choice! Please try again and select between 1 and {len(data)}.")
                    continue
            except ValueError:
                print("Please enter a valid number.")
                continue  
       
    except FileNotFoundError:
        print(f" Error: The file '{filename}' was not found.")
        return []

# Function to handle saving the notes.
def saveNote(noteData: str, noteFileName:str =None, saveLocation:str =None) -> bool:
    """Writes note information out to a text file.
    
    Args:
        noteData: The string of data that will be written to file
        noteFileName: If you wish to change the name of the file, by defualt it is `note` + time and date.
        saveLocation: If you wish to change the location of the file, by default it is saved in the same directory as this script.
        
    Returns:
        True: if the file was successfully created and written to.
        False: if there was an error.
        
    Function Author: Mason Hedger"""

    fileName = ""
    now = datetime.now()

    # Check if noteFileName is anything but default value.
    # We also double check that it is a string.
    if(noteFileName != None and type(noteFileName) is str):
        fileName = noteFileName + ".txt"
    else:
        # Otherwise, use the default file name
        fileName = "note" + now.strftime("%Y%m%d_%H_%M") + ".txt"

    # Check if saveLocation is anything but default value.
    # We also double check that it is a string.
    if(saveLocation != None and type(saveLocation) is str):
        fileName = saveLocation + "/" + fileName

    # Error handling
    try:
        # create and open file
        with open(fileName, "w") as noteFile:
            noteFile.write(noteData)

        # If we successfully wrote out, return true
        return True
    except Exception as e:
        # Warn via console.
        print(f"There was an issue saving file: {fileName}!! File not saved.")
        # Display error.
        print(e)

    # By Default, return False
    return False
def get_saved_notes(folder="."):
    """Finds every saved note. A file counts as a note if its second line
    is the 'Category: ...' line that new_note() writes.
    Returns a list of (file name, lines).

    Function Author: Christian Landa"""
    notes = []
    for fileName in os.listdir(folder):
        if fileName.endswith(".txt"):
            with open(os.path.join(folder, fileName), "r") as noteFile:
                lines = noteFile.read().splitlines()
            if len(lines) > 1 and lines[1].startswith("Category:"):
                notes.append((fileName, lines))
    return notes


def categorize_notes(folder="."):
    """ Groups the saved notes by their category and writes an organization plan.

    Function Author: Christian Landa"""
    categorized = {}
    for fileName, lines in get_saved_notes(folder):
        category = lines[1].replace("Category:", "").strip()
        categorized.setdefault(category, []).append(lines[0])

    if not categorized:
        print("There are no notes to organize.")
        return categorized

    with open("organization_plan.txt", "w") as plan:
        print("\n--=NOTES BY CATEGORY=--")
        for category in sorted(categorized):
            line = f"{category}: {', '.join(categorized[category])}"
            print(line)
            plan.write(line + "\n")
    print("\nOrganization plan saved to organization_plan.txt")
    return categorized


def analyze_notes(folder="."):
    """Shows basic stats about the saved notes.

    Function Author: Christian Landa"""
    word_counts = {}
    all_words = Counter()

    for fileName, lines in get_saved_notes(folder):
        words = " ".join(lines[2:]).lower().split()   # skip name and category
        word_counts[lines[0]] = len(words)
        all_words.update(words)

    if not word_counts:
        print("There are no notes to analyze.")
        return {}

    total = sum(word_counts.values())
    print("\n--=NOTES ANALYSIS=--")
    print(f"Total notes: {len(word_counts)}")
    print(f"Total words: {total}")
    print(f"Average words per note: {total / len(word_counts):.1f}")
    print(f"Longest note: {max(word_counts, key=word_counts.get)}")
    print(f"Most common words: {all_words.most_common(5)}")
    return word_counts

# function by Jacobi T.
def read_note(note_file_name):
    """Prints a saved note from the notes folder, line by line."""
    if not note_file_name.endswith(".txt"):
        note_file_name = note_file_name + ".txt"

    path = "notes/" + note_file_name

    try:
        with open(path, "r") as file:
            print("\n-== READING NOTE: " + note_file_name + " ==-")
            for line in file:
                print(line.strip())
            print("-" * 30)
    except FileNotFoundError:
        print("Error: that note was not found.")


def main_function():
    # Function by Elijah Morgan
    hostname = socket.gethostname()

    while True:
        print(f"\nHello {hostname}")
        print("[C] Create a new note")
        print("[B] Browse saved notes")
        print("[O] Organize notes by category")
        print("[A] Analyze notes")
        print("[E] Exit")
        
        choice = input(">> ").lower().strip()

        if choice == "c":
                
            print("\n --- CREATE NOTE ---")
            name, note_text = new_note()
            if name:
                if saveNote(note_text, name):
                    print("\nNote saved!") 
            # name = input("Enter note name: ")
            # print("Enter your note below. When finished, type [END]")

            # notel = []

            # while True:
            #     line = input()
            #     if line == "END":
            #         break
            #     notel.append(line)

            # note_info = name + "\n" + "\n".join(notel) + "\n---\n"

            # if saveNote(note_info, "notes", None):
            #     print("\nNote saved!")
        
        elif choice == "b":
            print("\n --- BROWSE NOTES ---")
            browse_notes()
                
        elif choice == "o":
            categorize_notes()

        elif choice == "a":
            analyze_notes()
                
        elif choice == "e":
            print("Exiting")
            sys.exit(0)

        else:
            print("Invalid choice. Type either C, B, O, A, or E")
        
def new_note():               # ===== Here begins Carlos G's new_note() code =====
    """Collect a new note from the user.

    Asks for a note name and a category, then
    reads lines until the user types END or [END].

    Parameters:
        None (all input comes from input()).

    Returns:
        tuple: (name, note_text), or ("", "")
        if the name or note is empty, so main
        knows not to save anything.

    Function Writer: Carlos G
    """
    # --- Step 1: get the note name ---
    # strip() removes extra spaces at the start and end
    # (Week 2 Strings: common string methods)
    name = input("Enter note name: ").strip()

    # An empty string counts as False, so "not name" is True when it's blank.
    # Checking first stops the user before they type a whole note.
    # (Week 3 Flow Control: the if statement and the not operator)
    if not name:
        print("Note name can't be blank. Nothing saved.")
        return "", ""

    # --- Step 2: get the category ---
    # title() makes "school" and "SCHOOL" both become "School"
    # (Week 2 Strings); a blank category becomes "General"
    category = input("Enter a category (School, Work, Personal...): ").strip().title()
    if not category:
        category = "General"

    print("Enter your note below. When finished, type END")

    # --- Step 3: collect the note one line at a time ---
    # A list holds the lines because we don't know how many there will be
    # (Week 2 Lists)
    lines = []

    # while True repeats until we hit break, since the user decides
    # when the note is done (Week 3 Flow Control: while loop and break)
    while True:
        line = input()

        # upper() makes "end", "End", and "END" all match, and the
        # in operator checks both spellings at once using a tuple
        # (Week 2 Strings, W5 Tuples: the in operator)
        if line.strip().upper() in ("END", "[END]"):
            break

        # Skip blank lines so one note isn't split into two when browsing
        if line.strip():
            lines.append(line)  # add the line to the end of the list (Week 2 Lists)

    # --- Step 4: don't save an empty note ---
    if not lines:
        print("Note was empty. Nothing saved.")
        return "", ""

    # --- Step 5: build the finished note ---
    # join() turns the list into one string with a new line between
    # each item (Week 2 Strings: the join method). The "Category:" line
    # is what Christian's categorize_notes() reads.
    note_text = name + "\n" + "Category: " + category + "\n" + "\n".join(lines) + "\n"

    # Return two values together as a tuple, so main gets the name
    # (for the file) and the text (to save) (W5 Tuples)
    return name, note_text                   # ===== End of Carlos G's new_note() code =====
main_function()
