import streamlit as st

from src.rsa import generate_keys, encrypt_text, decrypt_text
from src.monoalphabetic import encrypt as mono_encrypt
from src.monoalphabetic import decrypt as mono_decrypt
from src.columnar import encrypt as columnar_encrypt
from src.columnar import decrypt as columnar_decrypt


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="CryptoVault",
    page_icon="🔐",
    layout="wide"
)


# ============================================================
# SESSION STATE
# ============================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "public_key" not in st.session_state:
    st.session_state.public_key = None

if "private_key" not in st.session_state:
    st.session_state.private_key = None

if "p" not in st.session_state:
    st.session_state.p = None

if "q" not in st.session_state:
    st.session_state.q = None

if "n" not in st.session_state:
    st.session_state.n = None

if "phi" not in st.session_state:
    st.session_state.phi = None


# ============================================================
# FUNCTIONS
# ============================================================

def is_prime(number):
    if number < 2:
        return False

    if number == 2:
        return True

    if number % 2 == 0:
        return False

    i = 3

    while i * i <= number:
        if number % i == 0:
            return False
        i += 2

    return True


def add_history(cipher, operation, input_data, output_data):

    record = {
        "cipher": cipher,
        "operation": operation,
        "input": str(input_data),
        "output": str(output_data)
    }

    st.session_state.history.insert(0, record)

    st.session_state.history = (
        st.session_state.history[:20]
    )


def create_columnar_grid(message, key):

    text = message.replace(" ", "")
    text = text.replace("\n", "")
    text = text.replace("\r", "")

    key = key.strip()

    if not text or not key:
        return []

    columns = len(key)
    grid = []

    for i in range(0, len(text), columns):

        row = list(
            text[i:i + columns]
        )

        while len(row) < columns:
            row.append("")

        grid.append(row)

    return grid


# ============================================================
# CSS
# ============================================================

css = """
<style>

.stApp {
    background: #080d19;
}

.hero {
    background: #121d38;
    padding: 35px;
    border-radius: 20px;
    border: 1px solid #2b3d68;
    margin-bottom: 25px;
}

.hero-title {
    font-size: 44px;
    font-weight: 800;
}

.hero-subtitle {
    font-size: 20px;
    font-weight: 600;
    margin-top: 8px;
}

.hero-text {
    color: #b8c2d9;
    margin-top: 12px;
    line-height: 1.6;
}

.card {
    background: #121a2d;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #263451;
    min-height: 160px;
}

.card-icon {
    font-size: 30px;
}

.card-title {
    font-size: 20px;
    font-weight: 700;
    margin-top: 8px;
}

.card-text {
    color: #aeb8cf;
    margin-top: 10px;
    line-height: 1.5;
}

.section-title {
    font-size: 30px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 15px;
}

.footer {
    text-align: center;
    color: #78839d;
    padding: 30px;
}

</style>
"""

st.markdown(
    css,
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("🔐 CryptoVault")

    st.caption(
        "Educational Cryptography Laboratory"
    )

    st.divider()

    st.subheader("⚙️ Cryptography Settings")

    cipher = st.selectbox(
        "Select Cipher",
        [
            "RSA",
            "Monoalphabetic Substitution",
            "Columnar Transposition"
        ]
    )

    operation = st.radio(
        "Select Operation",
        [
            "Encrypt",
            "Decrypt"
        ]
    )

    st.divider()

    st.subheader("📌 Features")

    st.write("✅ Encryption")
    st.write("✅ Decryption")
    st.write("✅ RSA Key Generation")
    st.write("✅ How It Works")
    st.write("✅ Encryption History")
    st.write("✅ Input Validation")


# ============================================================
# HERO
# ============================================================

hero = (
    '<div class="hero">'
    '<div class="hero-title">🔐 CryptoVault</div>'
    '<div class="hero-subtitle">'
    'Multi-Cipher Encryption & Decryption System'
    '</div>'
    '<div class="hero-text">'
    'An interactive educational cryptography application '
    'demonstrating RSA, Monoalphabetic Substitution, '
    'and Columnar Transposition.'
    '</div>'
    '</div>'
)

st.markdown(
    hero,
    unsafe_allow_html=True
)


# ============================================================
# CIPHER CARDS
# ============================================================

col1, col2, col3 = st.columns(3)


with col1:

    st.markdown(
        '<div class="card">'
        '<div class="card-icon">🔐</div>'
        '<div class="card-title">RSA</div>'
        '<div class="card-text">'
        'Asymmetric cryptography using public '
        'and private keys.'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )


with col2:

    st.markdown(
        '<div class="card">'
        '<div class="card-icon">🔤</div>'
        '<div class="card-title">Monoalphabetic</div>'
        '<div class="card-text">'
        'Replaces plaintext characters using '
        'a fixed substitution mapping.'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )


with col3:

    st.markdown(
        '<div class="card">'
        '<div class="card-icon">📊</div>'
        '<div class="card-title">Columnar</div>'
        '<div class="card-text">'
        'Rearranges character positions using '
        'a transposition key.'
        '</div>'
        '</div>',
        unsafe_allow_html=True
    )


# ============================================================
# RSA
# ============================================================

if cipher == "RSA":

    st.markdown(
        '<div class="section-title">🔐 RSA Cryptography</div>',
        unsafe_allow_html=True
    )

    st.info(
        "RSA uses a public key for encryption "
        "and a private key for decryption."
    )

    col1, col2 = st.columns(2)

    with col1:

        p = st.number_input(
            "Enter prime number p",
            min_value=2,
            value=5,
            step=1
        )

    with col2:

        q = st.number_input(
            "Enter prime number q",
            min_value=2,
            value=11,
            step=1
        )

    if st.button(
        "🔑 Generate RSA Keys",
        use_container_width=True
    ):

        try:

            p = int(p)
            q = int(q)

            if not is_prime(p):

                st.error(
                    f"{p} is not a prime number."
                )

            elif not is_prime(q):

                st.error(
                    f"{q} is not a prime number."
                )

            elif p == q:

                st.error(
                    "p and q must be different."
                )

            else:

                public_key, private_key = generate_keys(
                    p,
                    q
                )

                n = p * q
                phi = (p - 1) * (q - 1)

                st.session_state.public_key = public_key
                st.session_state.private_key = private_key
                st.session_state.p = p
                st.session_state.q = q
                st.session_state.n = n
                st.session_state.phi = phi

                st.success(
                    "RSA keys generated successfully!"
                )

        except Exception as error:

            st.error(
                f"Key generation failed: {error}"
            )


    # --------------------------------------------------------
    # RSA KEY DISPLAY
    # --------------------------------------------------------

    if st.session_state.public_key is not None:

        st.subheader(
            "🧮 RSA Key Information"
        )

        e, n = st.session_state.public_key
        d, _ = st.session_state.private_key

        st.write(
            f"**p:** {st.session_state.p}"
        )

        st.write(
            f"**q:** {st.session_state.q}"
        )

        st.write(
            f"**n = p × q:** {st.session_state.n}"
        )

        st.write(
            f"**φ(n):** {st.session_state.phi}"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.success(
                f"🔓 Public Key: "
                f"{st.session_state.public_key}"
            )

        with col2:

            st.warning(
                f"🔐 Private Key: "
                f"{st.session_state.private_key}"
            )


        # ----------------------------------------------------
        # RSA ENCRYPT
        # ----------------------------------------------------

        if operation == "Encrypt":

            st.subheader(
                "🔒 Encrypt Message"
            )

            message = st.text_area(
                "Enter plaintext",
                placeholder="Enter your message..."
            )

            if st.button(
                "Encrypt Message",
                use_container_width=True
            ):

                if not message.strip():

                    st.warning(
                        "Please enter a message."
                    )

                else:

                    try:

                        result = encrypt_text(
                            message,
                            st.session_state.public_key
                        )

                        st.success(
                            "Message encrypted successfully!"
                        )

                        st.write(
                            "**Ciphertext:**"
                        )

                        st.code(
                            str(result)
                        )

                        add_history(
                            "RSA",
                            "Encrypt",
                            message,
                            result
                        )

                    except Exception as error:

                        st.error(
                            f"Encryption failed: {error}"
                        )


        # ----------------------------------------------------
        # RSA DECRYPT
        # ----------------------------------------------------

        else:

            st.subheader(
                "🔓 Decrypt Message"
            )

            encrypted_input = st.text_area(
                "Enter encrypted numbers",
                placeholder="Example: 8, 15, 27"
            )

            if st.button(
                "Decrypt Message",
                use_container_width=True
            ):

                if not encrypted_input.strip():

                    st.warning(
                        "Please enter encrypted numbers."
                    )

                else:

                    try:

                        numbers = []

                        for value in encrypted_input.split(","):

                            value = value.strip()

                            if value:

                                numbers.append(
                                    int(value)
                                )

                        if not numbers:

                            raise ValueError(
                                "No numbers entered."
                            )

                        result = decrypt_text(
                            numbers,
                            st.session_state.private_key
                        )

                        st.success(
                            "Message decrypted successfully!"
                        )

                        st.write(
                            "**Plaintext:**"
                        )

                        st.code(
                            result
                        )

                        add_history(
                            "RSA",
                            "Decrypt",
                            encrypted_input,
                            result
                        )

                    except ValueError:

                        st.error(
                            "Enter valid encrypted numbers "
                            "separated by commas."
                        )

                    except Exception as error:

                        st.error(
                            f"Decryption failed: {error}"
                        )


# ============================================================
# MONOALPHABETIC
# ============================================================

elif cipher == "Monoalphabetic Substitution":

    st.markdown(
        '<div class="section-title">'
        '🔤 Monoalphabetic Substitution Cipher'
        '</div>',
        unsafe_allow_html=True
    )

    st.info(
        "Each plaintext character is replaced "
        "with another character using a fixed key."
    )

    key = st.text_input(
        "Enter 26-letter substitution key",
        value="QWERTYUIOPASDFGHJKLZXCVBNM"
    )

    message = st.text_area(
        "Enter message",
        placeholder="Enter your message..."
    )


    if operation == "Encrypt":

        if st.button(
            "🔒 Encrypt Message",
            use_container_width=True
        ):

            if not message.strip():

                st.warning(
                    "Please enter a message."
                )

            else:

                try:

                    result = mono_encrypt(
                        message,
                        key
                    )

                    st.success(
                        "Message encrypted successfully!"
                    )

                    st.write(
                        "**Substitution Key:**"
                    )

                    st.code(
                        key.upper()
                    )

                    st.write(
                        "**Ciphertext:**"
                    )

                    st.code(
                        result
                    )

                    add_history(
                        "Monoalphabetic",
                        "Encrypt",
                        message,
                        result
                    )

                except ValueError as error:

                    st.error(
                        str(error)
                    )

                except Exception as error:

                    st.error(
                        f"Encryption failed: {error}"
                    )


    else:

        if st.button(
            "🔓 Decrypt Message",
            use_container_width=True
        ):

            if not message.strip():

                st.warning(
                    "Please enter ciphertext."
                )

            else:

                try:

                    result = mono_decrypt(
                        message,
                        key
                    )

                    st.success(
                        "Message decrypted successfully!"
                    )

                    st.write(
                        "**Plaintext:**"
                    )

                    st.code(
                        result
                    )

                    add_history(
                        "Monoalphabetic",
                        "Decrypt",
                        message,
                        result
                    )

                except ValueError as error:

                    st.error(
                        str(error)
                    )

                except Exception as error:

                    st.error(
                        f"Decryption failed: {error}"
                    )


# ============================================================
# COLUMNAR TRANSPOSITION
# ============================================================

else:

    st.markdown(
        '<div class="section-title">'
        '📊 Columnar Transposition Cipher'
        '</div>',
        unsafe_allow_html=True
    )

    st.info(
        "Columnar Transposition rearranges the "
        "positions of characters using a key."
    )

    key = st.text_input(
        "Enter transposition key",
        value="CODE"
    )

    message = st.text_area(
        "Enter message",
        placeholder="Enter your message..."
    )


    # --------------------------------------------------------
    # COLUMNAR ENCRYPT
    # --------------------------------------------------------

    if operation == "Encrypt":

        if st.button(
            "🔒 Encrypt Message",
            use_container_width=True
        ):

            if not message.strip():

                st.warning(
                    "Please enter a message."
                )

            elif not key.strip():

                st.warning(
                    "Please enter a key."
                )

            else:

                try:

                    result = columnar_encrypt(
                        message,
                        key
                    )

                    st.success(
                        "Message encrypted successfully!"
                    )


                    # ----------------------------------------
                    # GRID
                    # ----------------------------------------

                    st.subheader(
                        "📊 Encryption Grid"
                    )

                    grid = create_columnar_grid(
                        message,
                        key
                    )

                    if grid:

                        st.table(
                            grid
                        )


                    st.write(
                        "**Transposition Key:**"
                    )

                    st.code(
                        key.upper()
                    )

                    st.write(
                        "**Ciphertext:**"
                    )

                    st.code(
                        result
                    )

                    add_history(
                        "Columnar Transposition",
                        "Encrypt",
                        message,
                        result
                    )

                except ValueError as error:

                    st.error(
                        str(error)
                    )

                except Exception as error:

                    st.error(
                        f"Encryption failed: {error}"
                    )


    # --------------------------------------------------------
    # COLUMNAR DECRYPT
    # --------------------------------------------------------

    else:

        if st.button(
            "🔓 Decrypt Message",
            use_container_width=True
        ):

            if not message.strip():

                st.warning(
                    "Please enter ciphertext."
                )

            elif not key.strip():

                st.warning(
                    "Please enter a key."
                )

            else:

                try:

                    result = columnar_decrypt(
                        message,
                        key
                    )

                    st.success(
                        "Message decrypted successfully!"
                    )

                    st.write(
                        "**Plaintext:**"
                    )

                    st.code(
                        result
                    )

                    add_history(
                        "Columnar Transposition",
                        "Decrypt",
                        message,
                        result
                    )

                except ValueError as error:

                    st.error(
                        str(error)
                    )

                except Exception as error:

                    st.error(
                        f"Decryption failed: {error}"
                    )


# ============================================================
# HOW IT WORKS
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">'
    '📖 How It Works'
    '</div>',
    unsafe_allow_html=True
)


with st.expander(
    "🔐 RSA"
):

    st.write(
        "RSA is an asymmetric cryptographic algorithm."
    )

    st.write(
        "Step 1: Select two prime numbers p and q."
    )

    st.write(
        "Step 2: Calculate n = p × q."
    )

    st.write(
        "Step 3: Calculate φ(n) = (p − 1)(q − 1)."
    )

    st.write(
        "Step 4: Generate the public and private keys."
    )

    st.write(
        "Step 5: Encrypt using the public key."
    )

    st.write(
        "Step 6: Decrypt using the private key."
    )

    st.code(
        "Plaintext → Public Key → Encryption → Ciphertext"
    )

    st.code(
        "Ciphertext → Private Key → Decryption → Plaintext"
    )


with st.expander(
    "🔤 Monoalphabetic Substitution"
):

    st.write(
        "Each plaintext character is replaced "
        "according to a fixed substitution key."
    )

    st.write(
        "Example:"
    )

    st.code(
        "A → Q\n"
        "B → W\n"
        "C → E\n"
        "D → R"
    )

    st.code(
        "Plaintext → Substitution Key → Ciphertext"
    )

    st.code(
        "Ciphertext → Inverse Mapping → Plaintext"
    )


with st.expander(
    "📊 Columnar Transposition"
):

    st.write(
        "Columnar Transposition does not replace "
        "characters. It rearranges their positions."
    )

    st.write(
        "Example key: CODE"
    )

    st.code(
        "C   O   D   E\n"
        "H   E   L   L\n"
        "O   W   O   R\n"
        "L   D"
    )

    st.code(
        "Plaintext → Grid → Column Rearrangement → Ciphertext"
    )

    st.code(
        "Ciphertext → Grid Reconstruction → Plaintext"
    )


# ============================================================
# HISTORY
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">'
    '🕘 Encryption & Decryption History'
    '</div>',
    unsafe_allow_html=True
)


if len(st.session_state.history) == 0:

    st.info(
        "No operations have been performed yet."
    )

else:

    st.write(
        f"Total records: "
        f"{len(st.session_state.history)}"
    )

    for index, record in enumerate(
        st.session_state.history,
        start=1
    ):

        title = (
            f"{index}. "
            f"{record['cipher']} — "
            f"{record['operation']}"
        )

        with st.expander(title):

            st.write(
                "**Input:**"
            )

            st.code(
                record["input"]
            )

            st.write(
                "**Output:**"
            )

            st.code(
                record["output"]
            )


    if st.button(
        "🗑️ Clear History",
        use_container_width=True
    ):

        st.session_state.history = []

        st.rerun()


# ============================================================
# PROJECT SUMMARY
# ============================================================

st.divider()

st.subheader(
    "📌 Project Summary"
)

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Algorithms",
        "3"
    )

with col2:

    st.metric(
        "Operations",
        "2"
    )

with col3:

    st.metric(
        "History Records",
        len(st.session_state.history)
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    '<div class="footer">'
    '🔐 <b>CryptoVault</b><br>'
    'Multi-Cipher Encryption & Decryption System<br><br>'
    'RSA • Monoalphabetic Substitution • '
    'Columnar Transposition<br><br>'
    'Educational Cryptography Mini Project'
    '</div>',
    unsafe_allow_html=True
)