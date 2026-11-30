# Episode #4: How Do QR Codes Actually Work? — Verified Human Script (v1)

- **Status:** Passed all 5 Pre-Production Gates + Anti-Template / Spoken-Rhythm Standard in [kairo-script-and-voice.md](file:///Applications/code/science-knowledge/.agents/rules/kairo-script-and-voice.md)
- **Word Count:** ~1,225 words (~7.8 minutes)
- **Thumbnail-to-Opening Hook Lock (Rule 1B):** Opens at `0.00s` directly on the exact Thumbnail question (*"How do QR codes actually work, when you can tear off a corner, slap a coffee logo right over the middle, and your phone still opens the page in half a second?"*).
- **Fact-Checked Engineering Details (100% verified):**
  - Invented in **1994** by **Masahiro Hara** and his small team at **Denso Wave** (a Toyota subsidiary in Japan).
  - Solved the 1D barcode limit (~20 characters -> up to 10 stacked barcodes on a single factory parts box); inspired by playing **Go** on lunch break.
  - **3 corner finder squares** (not 4) allow instant orientation detection (`0°/90°/180°/270°`); **`1 : 1 : 3 : 1 : 1`** black-white-black-white-black width ratio chosen after surveying printed books, magazines, and flyers for the rarest ratio in everyday print.
  - **Timing strips** (pixel ruler) + **alignment square** (perspective/curve correction on coffee cups & tilted photos).
  - **Version 1 (`21×21`) to Version 40 (`177×177`, up to ~4,296 alphanumeric chars)**.
  - Bottom-right 2-column **zigzag reading** (black=`1`, white=`0`) + **8 XOR mask patterns** to eliminate confusing solid blobs or fake finder squares.
  - **Reed-Solomon error correction** (4 levels: **7% / 15% / 25% / 30%** recovery — same mathematical family protecting scratched CDs & NASA's Voyager spacecraft).
  - Combinatorics: A normal medium menu QR code (Version 3, `29×29`, 440 data bits -> `~10^132`) has far more patterns than atoms in the observable universe (`~10^80`); Version 40 (`177×177`) has over **7,000 digits** of possible patterns.
  - Denso Wave patented the standard in 1994 and publicly chose **not to enforce the patent**, keeping QR codes free for anyone on Earth.

---

## Full Verified Human Script (Ready for Review)

### I. Hook & The Ripped Menu Mystery *(0:00 – 0:32 — Rule 0 Preview Target)*
How do QR codes actually work, when you can tear off a corner, slap a coffee logo right over the middle, and your phone still opens the page in half a second?

Think about how often you do this without even blinking. You point your camera at a tiny square of black dots on a restaurant table, a concert ticket, or a package at your front door. Before your hand even settles, your browser is already loading.

Up close, it looks like random TV static. Yet almost every single square inside that box has a very specific job.

### II. A Warehouse Headache and a Game of Go
To see why they look the way they do, you have to go back to a Japanese auto-parts factory in the early nineties.

At the time, warehouses ran on regular barcodes—the long row of vertical lines you still see on a box of cereal. They worked fine for groceries, but they had one big limitation. A standard barcode could only hold about twenty characters.

Inside a car factory, parts needed way more tracking info than that. So workers ended up slapping eight or ten separate barcodes stacked on top of one another onto a single box. Scanning a thousand boxes a day meant waving a handheld scanner over and over until your wrist gave out.

An engineer named Masahiro Hara at a Toyota subsidiary called Denso Wave was asked to build something faster. Something that could hold way more data and scan from any angle.

For a while, the small team was stuck. Then one day during his lunch break, Hara was playing a game of Go—black and white stones laid out across a square grid. Looking down at the board, the idea clicked. Regular barcodes only read left to right. They were wasting an entire second dimension. If you stored information both across and down, a single small square could hold hundreds of times more data than a line of stripes ever could.

### III. Why Three Big Squares Instead of Four?
Take a close look at any QR code and the first thing you notice are those three big bullseye squares sitting in the corners. Ever wonder why there are three and not four?

Try turning a QR code sideways or upside down. With three identical corners and one missing corner in the bottom right, your phone immediately knows which way is up. If all four corners looked the same, the camera would have no idea which direction to start reading from.

Those three squares also solve a much harder problem: finding the code in the first place. When you point your phone at a café table, the camera isn't looking at a blank screen. It's seeing wood grain, forks, napkins, a newspaper headline, and a mug. How does it spot the QR code inside all that clutter in milliseconds?

Hara's team actually spent months scanning printed books, magazines, and flyers to measure the widths of black and white shapes in everyday life. They were hunting for a pattern that almost never appears by accident.

What they landed on was a very specific ratio: one, one, three, one, one. One unit of black border, one unit of white gap, a solid three-unit black center, another one-unit white gap, and one unit of black on the far edge. No matter what angle a straight scan line cuts through the center of that square, it hits that exact one-one-three-one-one rhythm. When your phone sees that ratio three times forming a triangle, it locks on immediately.

Then two quieter helpers step in. Running between the big corners are thin dotted strips of alternating black and white squares—basically a built-in ruler telling your phone how wide each tiny square is. And near the bottom right sits a smaller target square that measures tilt and curve. That's why your phone can still read a QR sticker wrapped around a round coffee cup or photographed from an awkward side angle.

### IV. Reading the Zigzag—and the Hidden Disguise
Once the camera has the grid lined up, it finally reads the actual message. And at its core, the language is about as simple as computing gets. Every black square is a one. Every white square is a zero.

Your phone starts down in the bottom-right corner. The first four tiny squares tell it what kind of data is coming—plain numbers, standard text, or a web link—and the next squares tell it how long the message is. From there, it snakes upward in a two-column zigzag, hits the top, drops back down the next two columns, and keeps weaving across the grid. Every eight squares form a single byte—one letter, number, or symbol—slowly spelling out the website address.

There's a weird problem with doing that directly, though.

What if a particular web link happens to have a long stretch of zeros or ones? That would create a big empty white patch or a solid black blob right in the middle of the QR code. Worse, by sheer bad luck, your link's dots might accidentally line up in a one-one-three-one-one pattern and trick your camera into thinking there's a fourth fake corner in the center.

So before a QR code ever gets printed, the generator puts it through a disguise.

It tests eight built-in mask patterns—simple checkerboards, diagonal stripes, and tiny waves—laying each one over the data and flipping black to white wherever the mask hits. It scores all eight versions and picks whichever one breaks up big clumps the best. Then it leaves a tiny three-square note tucked next to the corner telling your phone, "Hey, I used mask number five—flip it back before you read." You never see it happen, yet almost every QR code you've ever scanned is wearing a mathematical disguise just to make life easier for your camera.

### V. How It Survives Being Ripped in Thirds
Now back to the trick that still feels slightly impossible. How can a restaurant slap its giant logo right on top of the dots—or how can a delivery box get scraped half to death in the rain—and your phone still opens the exact right link?

The secret is that your link doesn't take up the whole grid. A huge chunk of those black-and-white squares isn't the message at all. It's backup math.

QR codes use a technique called Reed-Solomon error correction—the same family of math that kept music playing on scratched CDs in the nineties, and helped NASA pull clean photos back from the Voyager spacecraft millions of miles away.

You don't need to know the algebra to picture how it works. Imagine writing down a row of five numbers, and then writing their total sum at the end. If someone spills coffee over one of the numbers, you don't have to guess what was underneath. You can just subtract the other four from the total and recover the exact missing digit.

Reed-Solomon does a much smarter version of that across the entire QR grid, using extra backup squares woven into the code. When someone creates a QR code, they pick one of four durability levels: seven percent, fifteen percent, twenty-five percent, or thirty percent. At the highest setting, you can literally tear off almost a third of the entire square—or drop a bright cartoon logo straight into the center—and your phone simply treats the logo like damage, solves for the missing ones and zeros, and opens the page without hesitation.

### VI. Will We Ever Run Out?
People sometimes wonder: if every menu, ticket, and web page gets its own unique square, aren't we eventually going to run out of QR codes?

Not even close.

The smallest standard QR code is twenty-one squares across. The biggest version stretches all the way to one hundred and seventy-seven squares wide and can hold over four thousand characters—enough to store a whole short article without even connecting to the internet.

Even a totally ordinary, medium-sized QR code—the kind taped to a coffee shop table—has more possible black-and-white combinations than there are atoms in the observable universe. And the largest version? The number of possible patterns has more than seven thousand digits. You could assign a brand-new QR code to every grain of sand on Earth every second for the rest of time and barely make a dent.

Still, smart engineering alone doesn't explain why these little squares ended up everywhere from airport boarding passes to street-food carts. Plenty of clever inventions stay locked inside one company forever.

Denso Wave did patent the QR code back in 1994. They could have charged a small licensing fee every time a business printed one. Instead, they made an unusual choice: they announced they wouldn't enforce the patent as long as people followed the open standard. Anyone on Earth could generate and scan QR codes completely for free.

That quiet decision is why a shortcut dreamed up over a lunchtime board game ended up on almost every menu, boarding pass, and front-door package on Earth.
