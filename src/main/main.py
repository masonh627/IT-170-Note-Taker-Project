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
    """ Retrieves and displays all saved notes so the user can select and read a previous note. """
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
                        "body": "\n".join(current_note)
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
                choice = int(input("\nEnter the number of the note that you want to read: "))
                if choice == 0:
                    print("Exiting.")
                    break
                elif 1 <= choice <= len(data):
                    selected_note = data[choice -1 ]
                    print(f"\nREADING NOTE: \n-=={selected_note['title']} ==-\n")
                    print(selected_note['body'])
                    print("-" * 43)
                    break
                else:
                    print(f" Invalid choice. Please try again and select between 1 and {len(data)}.")
            except ValueError:
                print("Please enter a valid number.")

        while True:
            again = input("\nDo you want to read another note? (y/n): ")
            if again in ('y', 'yes'):
                while True:
                    try:
                        choice = int(input("\nEnter the number of the note that you want to read: "))
                        if choice == 0:
                            print("Exiting.")
                            break
                        elif 1 <= choice <= len(data):
                            selected_note = data[choice -1 ]
                            print(f"\nREADING NOTE: \n-=={selected_note['title']} ==-\n")
                            print(selected_note['body'])
                            print("-" * 43)
                            break
                        else:
                            print(f" Invalid choice. Please try again and select between 1 and {len(data)}.")
                    except ValueError:
                        print("Please enter a valid number.")
                    break
            elif again in ('n', 'no'):
                print("Exiting.")
                return data
            else:
                print("Please enter 'y' for Yes or 'n' for No.")
        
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

def main_function():
    # Function by Elijah Morgan
    hostname = socket.gethostname()

    while True:
        print(f"\nHello {hostname}")
        print("[C] Create a new note")
        print("[B] Browse saved notes")
        print("[E] Exit")
        
        choice = input(">> ").lower().strip()

        if choice == "c":
                
            print("\n --- CREATE NOTE ---")
            new_note()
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

        elif choice == "e":
            print("Exiting")
            sys.exit(0)

        else:
            print("Invalid choice. Type either C,B,E")
        
def new_note():
    # Function by Carlos G
    """Asks for a note name, a category, and the note text one line at a time.
    Stops when the user types END. Returns (name, note_text),
    or ("", "") if nothing was entered."""
    name = input("Enter note name: ").strip()
    if not name:
        print("Note name can't be blank. Nothing saved.")
        return "", ""

    category = input("Enter a category (School, Work, Personal...): ").strip().title()
    if not category:
        category = "General"

    print("Enter your note below. When finished, type END")
    lines = []
    while True:
        line = input()
        if line.strip().upper() in ("END", "[END]"):
            break
        if line.strip():          # skip blank lines
            lines.append(line)

    if not lines:
        print("Note was empty. Nothing saved.")
        return "", ""

    note_text = name + "\n" + "Category: " + category + "\n" + "\n".join(lines) + "\n"
    return name, note_text
main_function()

