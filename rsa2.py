import hashlib

# ---------------- RSA KEY GENERATION ----------------

p = 61
q = 53

n = p * q
phi = (p - 1) * (q - 1)

e = 17

# Modular inverse
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

d = mod_inverse(e, phi)

print("Public Key:", (e, n))
print("Private Key:", (d, n))


# ---------------- DIGITAL SIGNATURE ----------------

message = "NOOR"

hash_msg = int(hashlib.sha256(message.encode()).hexdigest(), 16)

# NOW n is defined ✅
hash_mod = hash_msg % n

signature = pow(hash_mod, d, n)

verified_hash = pow(signature, e, n)

print("\n--- Digital Signature ---")
print("Original Hash (mod n):", hash_mod)
print("Verified Hash:", verified_hash)

if verified_hash == hash_mod:
    print("Signature is VALID")
else:
    print("Signature is INVALID")


# ---------------- MODIFY MESSAGE ----------------

message2 = "NOORA"

hash_msg2 = int(hashlib.sha256(message2.encode()).hexdigest(), 16)
hash_mod2 = hash_msg2 % n

print("\nAfter modifying message:")

if verified_hash == hash_mod2:
    print("Signature is VALID")
else:
    print("Signature is INVALID (message changed)")