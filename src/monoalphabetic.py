# ==================================================
# MONOALPHABETIC SUBSTITUTION CIPHER
# ==================================================

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# --------------------------------------------------
# Validate Key
# --------------------------------------------------

def validate_key(key):

    key = key.upper()

    if len(key) != 26:
        raise ValueError(
            "Key must contain exactly 26 letters."
        )

    if not key.isalpha():
        raise ValueError(
            "Key must contain only alphabetic characters."
        )

    if len(set(key)) != 26:
        raise ValueError(
            "Key must contain 26 unique letters."
        )

    return key


# --------------------------------------------------
# Encryption
# --------------------------------------------------

def encrypt(text, key):

    key = validate_key(key)

    text = text.upper()

    encrypted = ""

    for character in text:

        if character in ALPHABET:

            index = ALPHABET.index(character)

            encrypted += key[index]

        else:

            # Keep spaces, numbers and symbols unchanged
            encrypted += character

    return encrypted


# --------------------------------------------------
# Decryption
# --------------------------------------------------

def decrypt(text, key):

    key = validate_key(key)

    text = text.upper()

    decrypted = ""

    for character in text:

        if character in key:

            index = key.index(character)

            decrypted += ALPHABET[index]

        else:

            # Keep spaces, numbers and symbols unchanged
            decrypted += character

    return decrypted


# --------------------------------------------------
# Test the Cipher
# --------------------------------------------------

if __name__ == "__main__":

    key = "QWERTYUIOPASDFGHJKLZXCVBNM"

    message = "HELLO WORLD"

    encrypted = encrypt(
        message,
        key
    )

    decrypted = decrypt(
        encrypted,
        key
    )

    print("Monoalphabetic Substitution Cipher")
    print("-----------------------------------")

    print("Key       :", key)

    print("Original  :", message)

    print("Encrypted :", encrypted)

    print("Decrypted :", decrypted)