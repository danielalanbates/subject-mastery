# Text Encoding

Here is an everyday failure, with a made-up customer. Someone named José signs up for an online store and gets a welcome email that greets them as Jos, then the first letter of the alphabet as a capital with a tilde over it, then a copyright sign. The single letter é has turned into two strange characters. This happens often enough that Japanese programmers have a word for garbled text of this kind, mojibake. Yet nothing was lost in transit; every byte arrived intact. So what went wrong?

The answer is that text in a computer is numbers by agreement. Each character is given a number, and the number is stored as bits. Garbled text means the bytes were written under one agreement and read under another. To see how, we need the two layers every such agreement has: which number each character gets, and how that number is written as bytes.

The first widely used agreement was the American Standard Code for Information Interchange, published in 1963. It used seven bits, so it had one hundred twenty-eight codes. They covered the English letters in both cases, the digits, punctuation, the space, and control codes such as the one that starts a new line. Capital J is seventy-four. Capital B is sixty-six and small b is ninety-eight, a difference of thirty-two, which in binary is a single bit, so changing case means flipping one bit. The digit zero is code forty-eight, not zero, a reminder that a character and the number it is given are different things.

Seven bits left no room for é, ñ or ü, let alone Greek, Arabic, Hindi or Chinese. In the following decades, makers of computers and operating systems used the eighth bit of the byte for one hundred twenty-eight extra characters, but each region filled those places differently. A byte that meant é in Western Europe meant something else in Russia or Greece.

Unicode, first published in 1991, replaced this patchwork with one numbering for all writing systems. Every character gets a code point, a number from zero to just over one million one hundred thousand, and the first one hundred twenty-eight match the old American code. By the mid-2020s Unicode covered well over one hundred fifty thousand characters, including historic scripts, mathematical symbols and emoji. Unicode settles the first layer. The é is code point two hundred thirty-three, and the euro sign is eight thousand three hundred sixty-four.

The second layer is the encoding: how code points become bytes. The dominant encoding, used by the great majority of web pages, is UTF eight, designed in 1992 by Ken Thompson and Rob Pike. It is variable-length. Code points up to one hundred twenty-seven take one byte, exactly as in the old American code, so old English text is already valid. Larger code points take two, three or four bytes. The first bits of each byte announce its role. A byte starting with zero stands alone. A byte starting one, one, zero begins a two-byte character, and one starting one, one, one, zero begins a three-byte character. A byte starting one, zero continues a character already begun. So a two-byte character has eleven bits left over to hold its code point.

Here is the worked case: encode é, code point two hundred thirty-three.

Step one: write two hundred thirty-three in binary: one, one, one, zero, one, zero, zero, one. That is eight bits, more than the seven a single byte allows, so it takes two bytes.

Step two: pad it to eleven bits by putting three zeros in front: zero, zero, zero, one, one, one, zero, one, zero, zero, one.

Step three: put the first five of those bits after the marker one, one, zero. The first byte is one, one, zero, zero, zero, zero, one, one, which is one hundred ninety-five.

Step four: put the last six bits after the marker one, zero. The second byte is one, zero, one, zero, one, zero, zero, one, which is one hundred sixty-nine.

Step five: read those two bytes under the wrong agreement, the common single-byte code for Western European languages. There, byte one hundred ninety-five is that capital letter with a tilde, and byte one hundred sixty-nine is the copyright sign. That is exactly the garbled greeting. The sender wrote UTF eight; the receiver assumed the older code. The cure is to label text with its encoding and read it accordingly.

Your turn. The euro sign is code point eight thousand three hundred sixty-four. How many bytes does UTF eight use for it? Answer before going on.

Two bytes hold eleven bits, enough for code points up to two thousand forty-seven. Eight thousand three hundred sixty-four is larger, so it needs the three-byte form, which holds sixteen bits, enough for code points up to sixty-five thousand five hundred thirty-five. The answer is three bytes. Most emoji lie beyond that and take four.

The usual mistake is to assume one character is one byte. José is four characters but five bytes in UTF eight. A program that cuts text at a fixed byte count can split a character in half, and a field limited to a number of bytes holds fewer Japanese characters than English ones.

You can now explain how a character becomes a number and then bytes, encode a code point in UTF eight by hand, and diagnose garbled text as a mismatch of agreements.

## Key ideas

- Text is stored as numbers by agreement, with one layer giving each character a number and a second layer, the encoding, turning numbers into bytes.
- The American Standard Code for Information Interchange of 1963 used seven bits for one hundred twenty-eight characters, enough for English but not for other languages.
- Unicode gives every character of the world's writing systems, emoji included, its own code point, and its first one hundred twenty-eight match the old code.
- UTF eight uses one to four bytes per character, with leading bits that mark each byte's role, so é becomes the bytes one hundred ninety-five and one hundred sixty-nine.
- Garbled text comes from reading bytes under a different encoding from the one used to write them.
- One character is not always one byte, so José is four characters but five bytes in UTF eight.
