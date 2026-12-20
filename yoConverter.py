import sys

def textToBinary(text):
    binary = ""
    for letter in text:
        asciiVal = ord(letter)
        binaryVal = bin(asciiVal)[2:]
        binary += binaryVal + " "
    return binary

def binaryToYo(binary):
    return "".join(map(lambda char: "y" if char == "1" else "o" if char == "0" else " ", binary))

def yoToBinary(yoText):
    return "".join(map(lambda char: "1" if char == "y" else "0" if char == "o" else " ", yoText))

def binaryToText(binary):
    text = ""
    for group in binary.split():
        text += chr(int(group, 2))
    return text

while True:
    choice = input("Type 1 to encode, 0 to decode, or 'exit' to stop: ")
    if choice == "1":
        text = input("Enter normal text: ")
        print(binaryToYo(textToBinary(text)))
        input("Press any key...")
    elif choice == "0":
        yoText = input("Enter yo-ish text: ")
        print(binaryToText(yoToBinary(yoText)))
        input("Press any key...")
    elif choice.lower() == "exit":
        sys.exit()
    else:
        input("ERROR!!!  Press any key...")
