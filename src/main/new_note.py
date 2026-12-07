def new_note():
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
    return name, note_text
