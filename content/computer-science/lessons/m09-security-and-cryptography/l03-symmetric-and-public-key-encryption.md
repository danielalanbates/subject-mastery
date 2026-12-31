# Symmetric and Public-Key Encryption

When the hotline between Washington and Moscow opened in August 1963, after the Cuban missile crisis, it was a teleprinter link. Each side's machine mixed every message with a punched key tape that was used only once, a scheme that cannot be broken if the tape is perfectly random. The hard part was not the mathematics. Fresh tapes had to be delivered to the other side, through the two countries' embassies, before any message could be sent. Every secret line in history faced that chore: to speak privately, two parties must already share a secret. So how does your browser speak privately with a website it has never contacted before?

Encryption turns readable data, the plaintext, into scrambled data, the ciphertext, using a key, so that only someone with the right key can reverse it. A principle stated by Auguste Kerckhoffs in 1883 still governs the field: assume the enemy knows your method, and let all the security rest in the key.

In symmetric encryption the same key both encrypts and decrypts. Here is the worked case, starting with the simplest symmetric cipher, built from the exclusive or operation of the logic gates lesson, which gives one when two bits differ and zero when they match.

Step one: encrypt. The message is one, zero, one, one, and the shared key is zero, one, one, zero. Combining them bit by bit with exclusive or gives one, one, zero, one. That is the ciphertext, and without the key it could be any four bits.

Step two: decrypt. Combining one, one, zero, one with the same key, zero, one, one, zero, gives back one, zero, one, one. Applying the key twice cancels it out.

Step three: see why the key is used only once. If two messages were encrypted with the same key, combining their ciphertexts would cancel the key and leave the two messages combined with each other, which is often enough to unpick both. That is why the hotline's tapes were never reused.

Step four: count the keys a group needs. Practical ciphers, such as the Advanced Encryption Standard adopted by the United States government in 2001, can safely reuse one short key for a long conversation. But every pair of people who want privacy still needs its own shared key. A thousand people need one thousand times nine hundred ninety-nine, divided by two: four hundred ninety-nine thousand five hundred keys, each delivered secretly.

Step five: check the key's strength. A one-hundred-twenty-eight-bit key has two to the one hundred twenty-eighth possible values, about three hundred forty billion billion billion billion. Trying a trillion keys a second, an attacker would need about ten billion billion years to try them all, roughly seven hundred eighty million times the present age of the universe. The weakness is not strength but getting the key there.

Public-key encryption, invented in the 1970s, removes that chore. Each person has a matched pair of keys. The public key is published for anyone; the private key never leaves its owner. Data locked with the public key opens only with the private key. Think of a locked mailbox with a slot: anyone can post a letter, and only the owner can open it. The pair is linked by mathematics believed to be hard to reverse, such as factoring very large numbers, which the P versus NP lesson placed in NP but not known to be among the hardest problems there. Public-key operations are far slower than symmetric ones.

So secure websites combine the two. When your browser connects, public-key mathematics lets it and the server agree on a fresh symmetric key that an eavesdropper watching every message cannot work out. From then on, all the page's data travels under fast symmetric encryption.

The key pair also runs in reverse, as a digital signature. The owner uses the private key to produce a signature for a message, computed from a short fingerprint of it, the subject of the next lesson. Anyone holding the public key can check that signature. If even one bit of the message changes, the check fails. So a signature proves who sent a message and that it arrived unaltered. Certificates, from the web lesson, are signatures of this kind: a certificate authority signs a statement that this public key belongs to this site's name.

Now a check. A club of fifty members wants every pair to be able to talk privately. How many shared keys does symmetric encryption need, and how many key pairs does public-key encryption need? And to send a private note to a member named Bo, whose key do you use? Answer before going on.

Symmetric encryption needs fifty times forty-nine, divided by two: one thousand two hundred twenty-five shared keys. Public-key encryption needs fifty key pairs, one per member. To write privately to Bo, you lock the note with Bo's public key, which only Bo's private key can open.

That last answer meets the usual mistake: muddling which key does what. To keep a message secret, you use the recipient's public key. To sign, you use your own private key. And a signature hides nothing; anyone with your public key can read a signed message and check it. Secrecy and signatures solve different problems. As of the mid-2020s, new public-key methods built to resist future quantum computers are being rolled out.

You can now encrypt and decrypt with exclusive or, explain why symmetric keys are hard to share, say which key encrypts and which signs, and describe how a secure website uses both kinds.

## Key ideas

- Symmetric encryption uses one shared key to encrypt and decrypt, as when combining one, zero, one, one with the key zero, one, one, zero by exclusive or gives one, one, zero, one.
- Every pair of people needs its own symmetric key, so a thousand people need four hundred ninety-nine thousand five hundred keys, each delivered secretly.
- Public-key encryption gives each person a public key that anyone can lock with and a private key that alone opens what was locked.
- Secure websites use public-key mathematics to agree on a fresh symmetric key, then encrypt the data symmetrically for speed.
- A digital signature is made with the sender's private key and checked with the matching public key, proving origin and integrity without hiding the message.
