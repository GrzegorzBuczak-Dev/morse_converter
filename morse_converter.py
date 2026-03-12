

MORSE_CODE = {
    "A": ".-",     "B": "-...",   "C": "-.-.",   "D": "-..",    "E": ".",
    "F": "..-.",   "G": "--.",    "H": "....",   "I": "..",     "J": ".---",
    "K": "-.-",    "L": ".-..",   "M": "--",     "N": "-.",     "O": "---",
    "P": ".--.",   "Q": "--.-",   "R": ".-.",    "S": "...",    "T": "-",
    "U": "..-",    "V": "...-",   "W": ".--",    "X": "-..-",   "Y": "-.--",
    "Z": "--..",

    "0": "-----",  "1": ".----",  "2": "..---",  "3": "...--",  "4": "....-",
    "5": ".....",  "6": "-....",  "7": "--...",  "8": "---..",  "9": "----."
}

MORSE_REVERSED = {v:k for k,v in MORSE_CODE.items()}


def encode(text):
    words = text.upper().split()
    encoded_words = []

    for word in words:
        encoded_letters = [MORSE_CODE[letter] for letter in word]
        encoded_words.append(" ".join(encoded_letters))

    return "   ".join(encoded_words)   
    

def decode(morse):
    groups = morse.split("   ")
    decoded_words = []
    for group in groups:
        decoded_word = "".join(MORSE_REVERSED.get(code,"?") for code in group.split(" "))
        decoded_words.append(decoded_word)
    
    return " ".join(decoded_words)

print("Welcome to the Morse Code Converter!")
operation = input("Select operation to perform (encode/decode):")
text = input("Enter your message: ")

if  operation.lower() == "encode":
    print(f"Your encoded message: {encode(text)}")

elif operation.lower() == "decode":
    print(f"Your decoded message: {decode(text)}")
    




