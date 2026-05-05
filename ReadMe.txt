It was a bit difficult to understand the exact requirements, specifically if I was being asked to encrypt and decrypt the message or the hash.
My code upholds confidentiality as you can not get the message from the hash and salt or encrypted message alone. You need the key.
My code upholds integrity as if anything is tampered with, the hashes will not match.
My code upholds availability as the encrypted data can be accessed and decrypted with the correct key.

Entropy is important for generating the key, which is needed to ensure the encrypted message is secure. A key with low entropy is less secure than a key with high entropy.