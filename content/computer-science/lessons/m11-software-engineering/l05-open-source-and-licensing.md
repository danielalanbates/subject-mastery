# Open Source and Licensing

On 27 September 1983 Richard Stallman, a programmer at the Massachusetts Institute of Technology, posted a message to Usenet newsgroups announcing the GNU project: a complete operating system, compatible with Unix, that anyone would be free to use, study, change and share. Two years later he founded the Free Software Foundation, and in 1989 it published the first version of the GNU General Public License, the GPL. In 1991 a Finnish student, Linus Torvalds, released the Linux kernel, and from 1992 it too was under the GPL. Software built this way now runs most web servers. How can programmers give code away and still set rules for it, and what do the different rules allow?

Start with the law. In most countries, including the United States, whoever writes code owns its copyright automatically, with no registration. Copyright gives the owner the exclusive right to copy, change and distribute the work. So code with no license attached is not free to use, even if it sits on a public website: others may read it but have no general permission to copy or reuse it. A license is the owner's written permission, with conditions. An open-source license grants the freedoms Stallman listed: to run the program for any purpose, to study and change it, which requires the source code, to give copies to others, and to share changed versions.

Open-source licenses come in two families. Permissive licenses ask almost nothing in return. The MIT license, one of the shortest, allows anyone to use, copy, change, merge, publish, distribute, sublicense and sell the software, on one condition: the copyright notice and the license text must be kept with all copies or substantial portions. The Apache License version two is also permissive, but it adds an explicit grant of any patents the contributors hold and asks that changed files be marked. Copyleft licenses, the family the GPL belongs to, use copyright to keep software open. If you distribute a program that includes GPL code, you must distribute the whole program under the GPL and make its complete source code available to those who receive it. You may still charge money for it.

Here is the worked case, a made-up startup building a photo-editing program from three open-source libraries: an image resizer under the MIT license, a networking library under Apache version two, and a face-blurring library under GPL version three.

Step one: the team uses the program only inside the company. None of the three licenses asks anything for private use, including private changes. Obligations begin when software is passed to someone else.

Step two: the startup sells a desktop version to customers. Now it is distributing all three libraries. For the resizer it must include the MIT copyright notice and license text. For the networking library it must include the Apache license and notices and mark any files it changed. The face-blurring library is the big one: because the program includes GPL code, the startup must release the entire program under the GPL and give customers its source code, and those customers may then share it. Exactly what counts as including is sometimes argued over, but bundling a library into one program is the case the GPL was written for. To keep their own code closed, they must replace that library before shipping.

Step three: the startup drops the desktop version and offers the editor only as a website. Customers use it through their browsers and never receive a copy. Under GPL version three, nothing has been distributed, so the source-code duty does not apply. A variant, the GNU Affero General Public License, was written to close this gap: it requires offering the source of a changed version to everyone who uses it over a network.

Now a check. A developer takes an MIT-licensed library, improves it, builds it into a commercial app and sells the app with its own code kept secret. Is that allowed, and what must the developer do? Answer before going on.

It is allowed. The MIT license permits use in closed, paid software. The one requirement is to keep the original copyright notice and license text with the copy of the library inside the app.

The usual mistake runs the other way from the public-website trap. People hear free software and think of price. Stallman's free means liberty, not cost: GPL software may be sold, and much permissively licensed code ends up in expensive closed products. The term open source, adopted in February 1998 by a group who soon founded the Open Source Initiative, was meant partly to avoid that confusion and to appeal to businesses. The two movements describe nearly the same licenses but give different reasons, one ethical and one practical.

Open-source projects are run by communities. Maintainers decide what goes in. Contributors propose changes as pull requests, which are reviewed just as the lesson on version control described, and users report problems in public issue lists. Some projects have one final decision maker, as the Linux kernel has had in Torvalds; others are governed by foundations with elected boards. Openness lets anyone inspect the code, but only if someone actually does. In April 2014 a serious flaw called Heartbleed was found in OpenSSL, encryption code used by a large share of secure websites, maintained at the time by a small, thinly funded team.

You can now explain why code needs a license, compare what permissive and copyleft licenses require, decide which duties apply for private use, distribution and a website, and describe how open-source projects make decisions.

## Key ideas

- Copyright in code is automatic, so code without a license may be read but not legally copied or reused.
- Permissive licenses such as MIT allow use in closed and paid software provided the copyright notice and license text are kept, and Apache version two adds a patent grant.
- The GPL requires that anyone who distributes a program including GPL code release the whole program under the GPL with its source, while still allowing it to be sold.
- License duties begin with distribution, so private use triggers none, and offering software only over the web triggers the GPL's source duty only under the Affero variant.
- Free in free software means liberty rather than price, and open-source communities run on maintainers, reviewed contributions and public issue tracking.
