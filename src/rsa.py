# CryptoVault - RSA Module
def is_prime(number):
    if number < 2:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True

# --------------------------------------------------
# 1. Calculate n
# --------------------------------------------------

def calculate_n(p, q):
    return p * q


# --------------------------------------------------
# 2. Calculate Euler's Totient Function
# --------------------------------------------------

def calculate_phi(p, q):
    return (p - 1) * (q - 1)


# --------------------------------------------------
# 3. Calculate Greatest Common Divisor
# --------------------------------------------------

def gcd(a, b):
    while b != 0:
        a, b = b, a % b

    return a


# --------------------------------------------------
# 4. Find a valid public exponent e
# --------------------------------------------------

def find_e(phi):
    for e in range(2, phi):

        if gcd(e, phi) == 1:
            return e

    raise ValueError("No valid value of e found.")


# --------------------------------------------------
# 5. Find private exponent d
# --------------------------------------------------

def find_d(e, phi):
    for d in range(1, phi):

        if (e * d) % phi == 1:
            return d

    raise ValueError("No valid value of d found.")


# --------------------------------------------------
# 6. Generate RSA keys
# --------------------------------------------------

def generate_keys(p, q):

    if not is_prime(p):
        raise ValueError("p must be a prime number.")

    if not is_prime(q):
        raise ValueError("q must be a prime number.")

    if p == q:
        raise ValueError("p and q must be different prime numbers.")

    n = calculate_n(p, q)

    phi = calculate_phi(p, q)

    e = find_e(phi)

    d = find_d(e, phi)

    public_key = (e, n)

    private_key = (d, n)

    return public_key, private_key
# --------------------------------------------------
# 7. Encrypt a single number
# --------------------------------------------------

def encrypt_number(message, public_key):

    e, n = public_key

    cipher = pow(message, e, n)

    return cipher


# --------------------------------------------------
# 8. Decrypt a single number
# --------------------------------------------------

def decrypt_number(cipher, private_key):

    d, n = private_key

    message = pow(cipher, d, n)

    return message


# --------------------------------------------------
# 9. Convert letters to numbers
# --------------------------------------------------

def text_to_numbers(text):

    numbers = []

    for character in text.lower():

        if character.isalpha():

            number = ord(character) - ord('a') + 1

            numbers.append(number)

    return numbers


# --------------------------------------------------
# 10. Convert numbers back to letters
# --------------------------------------------------

def numbers_to_text(numbers):

    text = ""

    for number in numbers:

        if 1 <= number <= 26:

            character = chr(ord('a') + number - 1)

            text += character

    return text


# --------------------------------------------------
# 11. Encrypt text
# --------------------------------------------------

def encrypt_text(text, public_key):

    numbers = text_to_numbers(text)

    encrypted_numbers = []

    for number in numbers:

        encrypted = encrypt_number(number, public_key)

        encrypted_numbers.append(encrypted)

    return encrypted_numbers


# --------------------------------------------------
# 12. Decrypt text
# --------------------------------------------------

def decrypt_text(encrypted_numbers, private_key):

    decrypted_numbers = []

    for number in encrypted_numbers:

        decrypted = decrypt_number(number, private_key)

        decrypted_numbers.append(decrypted)

    return numbers_to_text(decrypted_numbers)
    # --------------------------------------------------
# Test RSA
# --------------------------------------------------

p = 5
q = 11

public_key, private_key = generate_keys(p, q)

print("Public Key :", public_key)
print("Private Key:", private_key)

message = "abc"

encrypted = encrypt_text(message, public_key)

print("Original Message :", message)
print("Encrypted Message:", encrypted)

decrypted = decrypt_text(encrypted, private_key)

print("Decrypted Message:", decrypted)