import hashlib

# ---------------- RSA KEY GENERATION ----------------

# Step 1: Choose two prime numbers
p = 61
q = 53

# Step 2: Compute n
n = p * q

# Step 3: Compute Euler's Totient
phi = (p - 1) * (q - 1)

# Step 4: Choose e (must be coprime with phi)
e = 17

# Step 5: Compute d (modular inverse of e)
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

d = mod_inverse(e, phi)

print("Public Key (e, n):", (e, n))
print("Private Key (d, n):", (d, n))


# ---------------- ENCRYPTION ----------------

def encrypt(message):
    cipher = []
    for char in message:
        m = ord(char)  # convert char to number
        c = pow(m, e, n)
        cipher.append(c)
    return cipher


# ---------------- DECRYPTION ----------------

def decrypt(cipher):
    message = ""
    for c in cipher:
        m = pow(c, d, n)
        message += chr(m)
    return message


# ---------------- TEST ----------------

msg = "NOOR"
cipher = encrypt(msg)
decrypted = decrypt(cipher)

print("\nOriginal Message:", msg)
print("Encrypted:", cipher)
print("Decrypted:", decrypted)