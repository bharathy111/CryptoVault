# CryptoVault - Columnar Transposition Cipher


# --------------------------------------------------
# 1. Get column order from key
# --------------------------------------------------

def get_column_order(key):

    if not key:
        raise ValueError("Key cannot be empty.")

    key = key.upper()

    return sorted(
        range(len(key)),
        key=lambda i: (key[i], i)
    )


# --------------------------------------------------
# 2. Create encryption grid
# --------------------------------------------------

def create_grid(text, key):

    if not key:
        raise ValueError("Key cannot be empty.")

    text = text.replace(" ", "")

    columns = len(key)

    rows = []

    for i in range(0, len(text), columns):

        row = list(text[i:i + columns])

        while len(row) < columns:
            row.append("X")

        rows.append(row)

    return rows


# --------------------------------------------------
# 3. Encrypt
# --------------------------------------------------

def encrypt(text, key):

    grid = create_grid(text, key)

    column_order = get_column_order(key)

    encrypted = ""

    for column in column_order:

        for row in grid:

            encrypted += row[column]

    return encrypted


# --------------------------------------------------
# 4. Decrypt
# --------------------------------------------------

def decrypt(ciphertext, key):

    if not key:
        raise ValueError("Key cannot be empty.")

    ciphertext = ciphertext.replace(" ", "")

    columns = len(key)

    if len(ciphertext) % columns != 0:
        raise ValueError(
            "Invalid ciphertext length for this key."
        )

    rows_count = len(ciphertext) // columns

    column_order = get_column_order(key)

    grid = [
        [""] * columns
        for _ in range(rows_count)
    ]

    position = 0

    for column in column_order:

        for row in range(rows_count):

            grid[row][column] = ciphertext[position]

            position += 1

    decrypted = ""

    for row in grid:

        decrypted += "".join(row)

    return decrypted.rstrip("X")


# --------------------------------------------------
# 5. Test
# --------------------------------------------------

if __name__ == "__main__":

    message = "HELLOWORLD"

    key = "CODE"

    grid = create_grid(message, key)

    encrypted = encrypt(message, key)

    decrypted = decrypt(encrypted, key)

    print("Columnar Transposition Cipher")
    print("-----------------------------")

    print("Key       :", key)

    print("Grid:")

    print(" ".join(key))

    for row in grid:
        print(" ".join(row))

    print()

    print("Original  :", message)
    print("Encrypted :", encrypted)
    print("Decrypted :", decrypted)