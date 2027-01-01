# A field guide to UI & UX: the short version

Follow these when you design, build or review a screen. The full guide, with the reasons and drawings, is at https://arcade.line7.works/arcade/ux-laws

## UI: does it look right?

- **Text big enough to read:** Set body text to at least 16px. Go smaller only for things like captions and labels, and never under 12px.
- **Text that stands out:** Give all text a contrast of at least 4.5 to 1. That’s how far its color stands out from what’s behind it, and higher is easier to read. Big text, from 24px or 19px bold, can go down to 3 to 1. Measure every pair of colors, and fix any that fall short.
- **Lines that aren’t too wide:** Keep paragraphs to about 66 characters a line, spaces included, and never past 80, however wide the window gets.
- **Paragraphs that start at the same edge:** Left-align any text longer than two lines. Don’t center it, and don’t justify it, which means stretching it to both edges.
- **Loose paragraphs, tight headlines:** Set line spacing to at least 1.5 for paragraphs, and between 1 and 1.35 for headlines.
- **Prices that line up:** Line up on the right every column of numbers people compare or add up, in digits that are all the same width (tabular figures). Give every price in a column the same number of decimals, so the points line up too.
- **Two fonts at most:** Use 2 fonts at most on the whole screen: one for headlines, one for everything else. To make something stand out, change its size, or how bold it is. Never add a third font.
- **Color is never the only clue:** Never let color carry the meaning alone. Put a word beside it, or change the shape too, on errors, statuses, charts and links. The screen has to make sense in black and white.
- **One color, one job:** Keep one color for the things people can tap: buttons, links and switches. Never use it, or one close to it, on headings, dates, prices or anything else that does nothing when tapped. If a page has light and dark parts, pick one color for each, and underline links.
- **Words you can read on any photo:** Make light words on a photo, even big ones, reach at least 4.5 to 1 against its brightest spot. To pass on any photo, use pure white text and put a black layer at 54% or more between the photo and the words.
- **No gray text on a colored background:** Never put gray text on a colored background. Use a much lighter or much darker shade of the background’s own color, and make sure it reaches at least 4.5 to 1.
- **The main thing shows first:** Make the one thing people came to this screen for the biggest and boldest thing on it, and keep everything else quieter. Then blur a screenshot: it should still be the first thing you see.
- **More space between groups than inside them:** Put at least twice as much space between groups as there is between the things inside a group. If the lines in a group are 8px apart, leave 16px or more before the next group.
- **Gaps from one short list:** Take the gaps on a screen from one short list: 8, 16, 24 or 32px, and nothing in between. Go bigger only around main sections and at the sides of the page: 48, 64, 96 or 128px. Use the same size for the same job on every page.
- **Everything lines up with something:** Line up the left edge of everything on the screen with something else, apart from columns of numbers people compare, and short details across from their labels, such as “Time” and “8:20 AM”. Those line up on the right. Use as few left edges as you can. Indent something only to show that it belongs to the thing above it.
- **No box inside a box:** Take away any card or frame that only holds words and pictures if it’s inside another one, or if the screen reads just as well without it. Use space instead. Keep buttons, boxes people type in and parts that scroll.
- **Photos cropped, never stretched:** Crop photos to fit their space, never stretch or squash them. Keep the main thing in view. If a photo is 2px or more off its true shape on the screen, fix it.
- **Smaller corners inside bigger ones:** When one rounded box sits inside another, make the inside corner the outside corner minus the gap between them. In a card with 24px corners, a button 16px from the edge gets 8px corners. If the gap is as big as the corner or bigger, they don’t have to match. Just don’t make the inside corner the rounder one.
- **One icon family:** Take every icon from one icon set. Icons that sit together get the same size and line thickness. Never mix solid icons with outlined ones, and never use an emoji as an icon.
- **One main button:** Give each screen one main button, a solid one, for what most people came to do. Make every other button an outline or a plain link. The same button on every row of a list counts as one.
- **Buttons a thumb can hit:** Make everything people tap at least 44px tall and 44px wide, except a link inside a sentence. Leave at least 8px between one and the next, though rows in a list and days in a calendar may touch if each is at least 44px tall. Where there’s truly no room, never go under 24px.
- **Labels that stay put:** Put a label above every box people fill in, and keep it in view while they type and after. Never use placeholder text, the gray words inside a box, as the label.
- **A word with every icon:** Put a short word or two beside or under every icon, and keep it showing all the time, not only when a mouse is over it. A plus or minus button can go without.
- **Nothing scrolls sideways:** Make every page fit a screen 320px wide with no sideways scrolling. Shrink, wrap or stack whatever doesn’t fit. If a map, a big table or a row of cards has to scroll sideways, put it in a box that scrolls by itself, so the page stays still.
- **Nothing jumps while it loads:** Keep the page still while it loads: a layout shift score (CLS) of 0.1 or less. Save the right amount of room for every photo, ad, banner and video before it arrives, and never add anything above what’s already on the screen unless someone tapped for it.
- **Movement that’s quick:** If something can just change at once, let it. When it moves, keep it between 0.1 and 0.4 seconds: about 0.1 for a small switch, 0.2 to 0.3 for a menu or a pop-up. If someone has asked their phone or computer for less movement, show the change with no movement at all.

## UX: does it make sense?

- **Law of Proximity:** Pull what belongs together close, and leave clearly more room between one group and the next. Fix the spacing before you add lines or boxes.
- **Law of Common Region:** Put one outline or one patch of background around the things that belong together. Save it for groups that matter.
- **Law of Similarity:** Pick one look for each job and keep it everywhere. If it can’t be tapped, don’t let it look as if it can.
- **Law of Uniform Connectedness:** Join the things that relate with a line, an arrow or one shared shape. A link you can see beats a link you have to guess.
- **Law of Prägnanz:** In a logo, an icon, a chart or a layout, take away detail until taking away one more thing would break it. Then look at it small, from across the room.
- **Law of Closure:** When a row or a page has more than fits on the screen, let the edge cut through the next thing. Show enough of it that people can tell what it is.
- **Law of Continuity:** Set steps, menus, forms and price lists along one straight line or one smooth curve. Save the gaps for where one set ends and the next begins.
- **Von Restorff Effect:** Choose the one thing on the screen that matters most, such as the main button or a warning. Make it different, and keep everything around it calm. Don’t rely on color alone, since some people won’t see it.
- **Selective Attention:** Put news people need on the thing it’s about, where they already look, and not in a banner or a side column. Keep it as plain as the rest of the page.
- **Stroop Effect:** On anything that says yes or no, such as open and closed or paid and unpaid, make the word, the shape and the color agree. Then look at it in black and white, to check it doesn’t lean on the color.
- **Aesthetic-Usability Effect:** Line things up and finish the details, so people trust the screen. Then watch someone use it, because good looks can hide real problems, from you as well.
- **Hick’s Law:** On a menu, or any screen with a lot to pick from, sort the choices into a few clear kinds and show those first. Put the usual pick up front. Don’t trim so hard that people can’t tell what’s behind each one.
- **Choice Overload:** When people have to compare packages, plans or rooms, offer a few that are plainly different and line them up on what people care about. If two are nearly the same, drop one.
- **Analysis Paralysis:** When people might worry about picking wrong, such as a date, a deposit or a big order, let them change their mind, and say so right beside the button.
- **Principle of Least Effort:** When there are two ways to do something, make the one that’s best for the customer take the fewest steps. Never add steps to the other to hold people back.
- **Cognitive Bias:** Set every default to what the customer would choose with full information. Leave paid extras off. And test your own favorite idea as hard as the others.
- **Occam’s Razor:** Go through the screen piece by piece and ask what would go wrong without it. If the answer is nothing, take it out. Stop when the job would suffer.
- **Pareto Principle:** Find out what people really use. Give those few the most room and the most care, and keep the rest within reach. Often quoted as 80/20, but your own split may differ.
- **Campbell’s Law:** Before you reward people for a number, or judge the work by one, pick a number that’s hard to get without doing the job well. Look at more than one, talk to customers too, and ask how someone could cheat it.
- **Fitts’s Law:** Make anything tappable at least as big as a fingertip, 44px tall and wide, with space around it. Put the main button close to where people’s attention already is.
- **Accot-Zhai Steering Law:** On sliders, menus that open out of other menus, and anything people drag, make the path short and wide, with some slack around it that people can’t see. For an exact number, add plus and minus buttons or a box to type in.
- **Simon Effect:** When an alert or an alarm shows up on one side of the screen, put the button that answers it on the same side.
- **Doherty Threshold:** Show that you heard the tap right away, even when the real work takes longer. If there’s a wait, say what’s happening, and never show progress that isn’t real.
- **Feedback:** After every order, payment, booking or save, say what went through and what comes next, right where they tapped. If it failed, say that too.
- **Postel’s Law:** When people type in a phone number, a date or a search, accept every reasonable way of writing it, then store and show it one clean way. Ask again only when you truly can’t tell what they meant.
- **Constraints:** Block choices that can’t work, such as days you’re closed, and say why. Only block what truly can’t: if someone’s answer is fine but written oddly, take it.
- **Parkinson’s Law:** On a booking, a sign-up or any other chore, say honestly how long it takes, then make it shorter than people expect. Fill in what you already know and let them correct it. No countdown clocks.
- **Flow:** When people are doing something in a rhythm, such as entering scores or taking orders, save as they go, confirm it quietly and bring up the next step. Hold everything else until they’ve finished.
- **Jakob’s Law:** Make the parts every site has, such as menus, carts, search and sign-in, look and work the way people already know. Be original in what you offer. When you must change something people use, let them keep the old way for a while.
- **Mental Model:** Listen to what customers call things and use those words, in the order they’d do it. Try it on someone who has never seen it.
- **Conceptual Model:** When something has stages or rules people can’t see, such as a hold, a deposit or a waiting list, show how it works on the spot, in a small picture or a sentence.
- **Affordances:** Ask what people will want to do with each phone number, address, date and code on the screen, then make it able to do that, such as call, copy or save. Try it on a real phone.
- **Signifiers:** Give anything that swipes, turns over, opens or drags a clue people can see: a turned corner, an arrow, a word. Then ask someone new what they think they can do.
- **Discoverability:** Put a useful feature where people are at the moment they’d want it, not where it fits in your menus.
- **Mapping:** When a button stands for something in the room, such as a lamp or a table, lay the buttons out the way the real things are. And let up mean more and down mean less.
- **Cognitive Dissonance:** Once a customer has made a big choice, back them up with a reason that’s true. If the pick really is wrong for them, say so before they pay.
- **Paradox of the Active User:** Let people get going and learn as they go. Put a short hint next to each thing at the moment it’s needed, and make mistakes easy to undo.
- **Tesler’s Law:** When there’s something complicated underneath, such as taxes, schedules or shipping, have the app work it out so the customer doesn’t have to. Let the curious see how it’s done, but don’t make it the price of entry.
- **Cognitive Load:** Lead with what people came for, in the order they’d ask. Cut what doesn’t help, and put the rest further down.
- **Working Memory:** When a job takes more than one step or screen, carry people’s choices forward and keep them in sight until it’s done. Let the screen do the remembering.
- **Short-Term Memory:** Keep codes, confirmations and error messages on the screen until they’ve been used, and make them easy to find again.
- **Miller’s Law:** When people have to carry a code or a number in their head, keep it short, and split a long one into small sets. This is about memory, not menus: people can look over a long list just fine while it’s in front of them.
- **Chunking:** Cut a long number, form or page where people would naturally pause, and give each piece a name or a total.
- **Serial Position Effect:** In a menu, a list or a row, give the first and last spots to the two things you most need people to find. Let the middle hold what they can afford to forget.
- **Goal-Gradient Effect:** On anything people work toward, such as a loyalty card or a long form, show the finish line and the real distance to it. Never pad the count to make people feel closer than they are.
- **Zeigarnik Effect:** When people leave something half done, save it, show it first thing next time, and drop them back at the exact spot. Let them throw it away too. Don’t nag.
- **Peak-End Rule:** In anything a customer goes through, find the high point and the last screen, and put your best work there. Find the worst moment too, and fix it first.
