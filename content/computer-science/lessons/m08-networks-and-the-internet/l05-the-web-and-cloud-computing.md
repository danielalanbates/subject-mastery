# The Web and Cloud Computing

In 1994 Lou Montulli, a programmer at Netscape, ran into a limit built into the web. A web server forgot each visitor the moment it answered. Every request came as if from a stranger, so an online shopping basket had nowhere to live. His fix was a short piece of text that a server could hand to the browser, and that the browser would hand back with every later request to the same site. He called it a cookie, after an older programmers' term for a token passed between programs. How does a browser actually ask for a page, what does the secure version add, and where do the servers that answer now live?

The web, proposed by Tim Berners-Lee in 1989, runs on the hypertext transfer protocol, or HTTP, an application-layer protocol. A browser sends a request made of a method, a path and some headers. The method get asks for a resource; post sends data, such as a form. The path names the page wanted, and the headers add details such as the site's name and any cookies. The server sends back a response: a status code, its own headers, then the content itself. Two hundred means success, four hundred four means not found, and five hundred means the server itself failed. A page usually names dozens of images and scripts, and the browser requests each one too.

HTTP is stateless: each request stands alone, unlinked to the one before. Cookies supply the missing memory. When you sign in, the server sends a header asking the browser to store a cookie, usually a long random session number. The browser returns it with every later request to that site, and the server uses it to look up your basket or your account. Cookies placed by other companies inside the pages you visit are another matter, and the security module returns to them.

Plain HTTP crosses the network as readable text, visible to anyone on the same Wi-Fi or along the route. The secure version, HTTPS, sends the same requests inside an encrypted channel, today provided by a protocol called Transport Layer Security. It adds three things. Confidentiality means eavesdroppers see only scrambled bytes, although they can still see which site's address you contacted. Integrity means any tampering on the way is detected. Authentication means the server proves it controls the site's name, by presenting a certificate signed by a certificate authority that your browser already trusts. How the encryption and signatures work is the subject of the security module.

Here is the worked case: opening the basket page of a made-up bookshop's secure site, which you visited yesterday.

Step one: the browser looks up the site's name through the Domain Name System and gets an internet protocol address.

Step two: it opens a TCP connection to that address, with the three-way handshake from two lessons ago, on port four hundred forty-three, the number set aside for the secure web.

Step three: the secure handshake. The server sends its certificate. The browser checks that the name on it matches the site, that a trusted authority signed it and that it has not expired. The two sides then agree on fresh keys.

Step four: the browser sends, encrypted, a get request for the basket page, with headers naming the site and carrying the cookie the shop set yesterday.

Step five: the server finds your session from the cookie, builds the page listing your two books, and replies with status two hundred. The browser then requests the cover images over the same connection.

Where is that server? Increasingly, in the cloud. Cloud computing is renting computing power, storage and software from a provider's large data centers, paying for what you use. Amazon began renting storage and computing this way in 2006, and Microsoft, Google and others followed. The key technique is virtualization: one physical server is divided into several virtual machines, each behaving like a separate computer, so many customers share hardware without seeing each other. Customers rent bare virtual machines, platforms that run their code, or finished software used through a browser, such as web email.

Now a check, with made-up figures. A shop needs five servers for most of the year but fifty during a two-week sale. Owning enough for the peak means fifty servers all fifty-two weeks. Renting means five servers for fifty weeks plus fifty for two. Counting server-weeks, how many times more per server-week could renting cost and still come out cheaper? Answer before going on.

Owning means two thousand six hundred server-weeks. Renting means two hundred fifty plus one hundred, three hundred fifty. Two thousand six hundred divided by three hundred fifty is a little over seven, so renting could cost seven times as much per server-week and still win, before counting staff, power and buildings. You pay for the peak only while it lasts. The costs are dependence on one provider, outages that hit many customers at once, and data held on someone else's machines.

The usual mistake is to read the padlock that browsers show for HTTPS as a sign that a site is honest. It means only that your connection is encrypted to whoever controls that name. Certificates are quick and often free to get, so a fraudster's lookalike site can show one too. The name itself is what needs checking, a habit the phishing lesson builds.

You can now trace a secure page load from name lookup to status code, explain how cookies give a stateless protocol a memory, and weigh renting computing against owning it.

## Key ideas

- A browser fetches a page with an HTTP request of method, path and headers, and the server replies with a status code such as two hundred or four hundred four, headers and content.
- HTTP is stateless, so cookies, small values the server asks the browser to store and return, let a site recognize a returning visitor.
- HTTPS wraps HTTP in Transport Layer Security, adding confidentiality, tamper detection and a certificate proving the server controls the site's name.
- A padlock means an encrypted connection to whoever holds the name, not that the site is trustworthy.
- Cloud computing rents shared data-center machines, divided into virtual machines, so a shop pays for fifty servers only during the two weeks it needs them.
