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
