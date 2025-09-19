alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


def encrypt(original_text, shift_amount, goal):
    encrypted = ""
    for letter in original_text.lower():
        if letter in alphabet:
            index = alphabet.index(letter)
            if direction == "encode":
                index = (index + shift_amount) % len(alphabet)
            elif direction == "decode":
                index = (index - shift_amount) % len(alphabet)
            letter = alphabet[index]
            encrypted += letter
        else:
            encrypted += letter
    return encrypted

while True:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    if direction.lower() not in ["encode", "decode"]:
        print("Invalid option")
        continue
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))
    function = encrypt(text, shift, direction)
    print(f"The {direction}d message is: {function}")

    again = input("Type 'yes' to continue:\n").lower()
    if again != "yes":
        print("Goodbye!")
        break