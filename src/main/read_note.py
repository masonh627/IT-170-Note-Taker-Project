import os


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
