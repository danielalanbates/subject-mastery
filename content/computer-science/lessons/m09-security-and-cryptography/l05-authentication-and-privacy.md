# Authentication and Privacy

In August 2012 attackers took over the online accounts of Mat Honan, a technology journalist, and erased his phone, tablet and laptop from afar, along with family photos he had never backed up. No password was cracked. Using details gathered from one company's support line, the attackers persuaded another company's support staff that they were Honan. His billing address and the last four digits of his credit card were accepted as proof of identity. Card digits like those appear on receipts, and an address is known to anyone who has sent you mail. What should count as proof that you are you, and what do the systems you use learn about you along the way?

Authentication is proving an identity to a system. The proofs come in three kinds, called factors: something you know, such as a password or a PIN; something you have, such as a phone or a hardware security key; and something you are, such as a fingerprint or a face. Honan's case shows the weakness of the first kind when the thing known is not secret. Multi-factor authentication requires proofs of two different kinds, so an attacker must steal two very different things, perhaps a password from a breach and a phone from a pocket.

Here is the worked case: three ways of signing in, each facing a phishing page that copies a real site's sign-in form, as in the phishing lesson.

Step one: password only. The victim types the password into the fake page. The attacker carries it to the real site and is in.

Step two: password plus a one-time code from a text message or a phone app. Codes defeat passwords stolen in bulk from breaches, because the attacker lacks the phone. But on a phishing page the victim types the code too, and an attacker relaying everything to the real site within seconds can still get in.

Step three: a passkey. When you create one, your device makes a key pair for that site alone, from the encryption lesson, keeps the private key and gives the site only the public key. To sign in, the site sends a fresh random challenge, and your device signs it once you confirm with a fingerprint, face or PIN. Crucially, the browser offers a passkey only to the exact site name it was made for. A lookalike site gets no signature at all, so there is nothing to relay.

Step four: a breach of the site. A stolen database of passkey users holds only public keys, which cannot sign anything. Compare the hashing lesson, where stolen hashes could still be guessed.

Now a check. Which of these are multi-factor: a password plus the answer to a security question; a password plus a code from a phone app; a passkey on a phone that you confirm with your fingerprint? Answer before going on.

The first is not: a password and a security answer are both things you know, and answers such as a mother's maiden name are often findable, like Honan's billing address. The second is: something you know plus something you have. The third is too: the phone holding the private key is something you have, and the fingerprint is something you are, checked on the phone and never sent to the site.

Privacy is the other side of the same question: not who you are to a system, but what it, and others, learn about you. Services collect what you give them and much you never typed: location, device, contacts, purchases, the times you are active. Tracking extends this across sites. When a page includes content from an advertising company, your browser fetches it and sends along that company's cookie, the device from the web lesson. A company present on thousands of sites can thus assemble a browsing history under one identifier. Some browsers block such third-party cookies by default, and trackers have answered with fingerprinting, recognizing a device by its particular mix of settings.

The usual mistake is to believe that data without names is anonymous. In work published in 2000, Latanya Sweeney estimated that about eighty-seven percent of Americans could be identified uniquely by just three facts: their five-digit postal code, full date of birth and sex. Combine a few ordinary details and a person stands out, so removing names alone rarely protects anyone.

Two kinds of protection push back. The first is law. The European Union's General Data Protection Regulation, in force since May 2018, requires a lawful basis for processing personal data and gives people rights to see and erase their data. Fines can reach four percent of a company's worldwide annual turnover, or twenty million euros if that is higher. In the United States, protection is a patchwork; California's consumer privacy law, in effect since 2020, gives residents rights to know, delete and opt out of the sale of their data. The second is encryption. Encryption in transit, as with HTTPS, hides data from eavesdroppers but not from the service itself. End-to-end encryption keeps the keys only on the users' own devices, so even the provider cannot read the messages, though it may still see who talked to whom, and when.

You can now classify authentication factors, explain why a passkey resists phishing when a code does not, describe how cross-site tracking works, and say why removing names does not make data anonymous.

## Key ideas

- Authentication uses three kinds of factor, something you know, have or are, and multi-factor sign-in needs two different kinds, not two of the same.
- A one-time code can be relayed from a phishing page, but a passkey signs a challenge only for the exact site it was made for.
- A site storing passkeys holds only public keys, so a breach yields nothing that can be used to sign in.
- Third-party cookies and device fingerprinting let one company follow a person across many sites.
- Sweeney estimated in 2000 that postal code, date of birth and sex identify about eighty-seven percent of Americans uniquely, so removing names rarely makes data anonymous.
- Privacy law such as the European Union's regulation of 2018, and end-to-end encryption, limit what organizations can collect and read.
