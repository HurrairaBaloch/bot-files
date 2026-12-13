# Password hashing demo (stdlib only). scrypt is on the OWASP acceptable list (Argon2id is first choice).
# The lines shown on screen are copied verbatim from this file.
from hashlib import scrypt
from hmac import compare_digest
from os import urandom

def hash_pw(pw, salt):
    return scrypt(pw, salt=salt,
                  n=2**14, r=8, p=1)

salt = urandom(16)
stored = hash_pw(b"hunter2", salt)
guess = hash_pw(b"hunter2", salt)
ok = compare_digest(guess, stored)
wrong = compare_digest(hash_pw(b"hunter3", salt), stored)

# one-way: the stored value is 64 random-looking bytes, not the password
assert b"hunter2" not in stored and len(stored) == 64
print(f"right password -> {ok}")
print(f"wrong password -> {wrong}")
