# --- The Morse Code Dictionary ---
# This dictionary is our lookup table for text to Morse code.
MORSE_CODE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...',
    '8': '---..', '9': '----.',
    '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.',
    '!': '-.-.--', '/': '-..-.', '(': '-.--.', ')': '-.--.-',
    '&': '.-...', ':': '---...', ';': '-.-.-.', '=': '-...-',
    '+': '.-.-.', '-': '-....-', '_': '..--.-', '"': '.-..-.',
    '$': '...-..-', '@': '.--.-.', ' ': '/'
}


# --- The Reverse Morse Code Dictionary ---
# This is our lookup table for translating Morse code back to text.
REVERSE_MORSE_CODE = {value: key for key, value in MORSE_CODE.items()}


def text_to_morse(text):
    """Converts a string of text to Morse code."""
    # Convert text to all uppercase for matching.
    text = text.upper()

    # Store the Morse code parts here.
    morse = []

    # Loop through each character of the text.
    for char in text:
        # Find the Morse code in our dictionary and add it.
        if char in MORSE_CODE:
            morse.append(MORSE_CODE[char])
        else:
            # Mark unknown characters with a question mark.
            morse.append('?')

            # Join all the Morse code characters with a space.
    return ' '.join(morse)


def morse_to_text(morse):
    """Converts a string of Morse code back to text."""
    # Split the Morse code string by spaces to get individual characters.
    text_parts = []

    # This loop gets each Morse code part.
    for code in morse.split(' '):
        # Look up the text character for the Morse code.
        if code in REVERSE_MORSE_CODE:
            text_parts.append(REVERSE_MORSE_CODE[code])
        else:
            # Mark unknown code with a question mark.
            text_parts.append('?')

    # Join all the text characters.
    return ''.join(text_parts)


# --- Main Program Loop ---
print("=== Dual-Direction Morse Code Translator ===")
while True:
    # Get user input.
    message = input("\nEnter text to convert (or 'quit' to exit): ")

    # Check if the user wants to quit.
    if message.lower() == 'quit':
        print("Goodbye!")
        break

    # Check if the input contains Morse code characters.
    if '.' in message or '-' in message:
        # Translate from Morse code to text.
        translated_message = morse_to_text(message)
        print("Text:", translated_message)
    else:
        # Translate from text to Morse code.
        translated_message = text_to_morse(message)
        print("Morse Code:", translated_message)