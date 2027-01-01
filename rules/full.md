# A field guide to UI & UX

Every rule, law and method, with the reasons. Follow them when you design, build or review a screen. The drawings are at https://arcade.line7.works/arcade/ux-laws

## UI: does it look right?

### Text

#### UI 1. Text big enough to read

Body text: at least 16px.

- Why: Small text is hard to read at arm’s length, above all in a dim bar.
- Check it: Hold your phone at arm’s length. If you have to bring it closer to read a sentence, the text is too small.
- Do this: Set body text to at least 16px. Go smaller only for things like captions and labels, and never under 12px.
- Source: Guideline. The US government’s design system asks for 16px or more for most text. The 12 is our own line. [Typography on designsystem.digital.gov](https://designsystem.digital.gov/components/typography/)

#### UI 2. Text that stands out

At least 4.5 to 1 against what’s behind it, or 3 to 1 for big text.

- Why: Pale words are hard work, and they get harder for most of us with age. Pale gray on a pale screen can look tidy to you and blank to a customer.
- Check it: Turn your phone’s brightness most of the way down. Any words that fade before the rest are too pale.
- Do this: Give all text a contrast of at least 4.5 to 1. That’s how far its color stands out from what’s behind it, and higher is easier to read. Big text, from 24px or 19px bold, can go down to 3 to 1. Measure every pair of colors, and fix any that fall short.
- Source: Standard. It’s in WCAG, the standard for making websites work for everyone, at level AA. The brightness test is ours, and it’s only a rough one: your AI can measure the real number. [Contrast on w3.org](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

#### UI 3. Lines that aren’t too wide

About 66 characters across, never past 80.

- Why: At the end of a long line, your eye has to travel all the way back to find the next one. Some people with poor sight or a reading disability lose their place.
- Check it: Open the page on a computer, with the window as wide as it goes. Count the letters and spaces in one full line of a paragraph. Past 80, it’s too wide.
- Do this: Keep paragraphs to about 66 characters a line, spaces included, and never past 80, however wide the window gets.
- Source: Guideline. The US government’s design system says 45 to 90 characters for most text, and calls 66 a good target for long reads. The 80 is from WCAG, the standard for making websites work for everyone, at its strictest level, AAA. [Typography on designsystem.digital.gov](https://designsystem.digital.gov/components/typography/) [Visual presentation on w3.org](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)

#### UI 4. Paragraphs that start at the same edge

Left-align anything longer than a line or two, and don’t stretch it to both edges.

- Why: With one straight edge, your eye knows where each new line starts. Center a paragraph and you have to find it again every time.
- Check it: Put a finger where the first line starts and slide it straight down. Every line should start right beside it.
- Do this: Left-align any text longer than two lines. Don’t center it, and don’t justify it, which means stretching it to both edges.
- Source: Guideline. The US government’s design system says to line text up on the left, and that browsers don’t yet stretch it to both edges well enough. It says centered text has its place. “A line or two” is where we draw that line. [Typography on designsystem.digital.gov](https://designsystem.digital.gov/components/typography/)

#### UI 5. Loose paragraphs, tight headlines

Line spacing of at least 1.5 for paragraphs, and 1 to 1.35 for headlines.

- Why: Without space between the lines of a paragraph, it’s hard to tell one from the next. Too much of it in a headline, and one thought looks like two.
- Check it: Find a paragraph: you should see a clear stripe of empty space between its lines. Then find a headline that takes two lines. It should look like one block, not two headlines.
- Do this: Set line spacing to at least 1.5 for paragraphs, and between 1 and 1.35 for headlines.
- Source: Guideline. Both numbers are from the US government’s design system. Line spacing is counted in text sizes: 1.5 on 16px text puts the lines 24px apart. What a loose headline looks like is our own view. [Typography on designsystem.digital.gov](https://designsystem.digital.gov/components/typography/)

#### UI 6. Prices that line up

Numbers people compare or add up sit on the right, in digits that are all the same width.

- Why: A column of prices is there to be compared. When the digits don’t line up, a big number can look like a small one: $1,111.00 can come out narrower than $888.00.
- Check it: Look down a column of prices. Do the decimal points make one straight line?
- Do this: Line up on the right every column of numbers people compare or add up, in digits that are all the same width (tabular figures). Give every price in a column the same number of decimals, so the points line up too.
- Source: Guideline. The UK government’s design system puts numbers you compare on the right. Google’s older design guide asks for even digits in tables. Doing the same for numbers you add up is our own addition, and so is matching the decimals. [Table on design-system.service.gov.uk](https://design-system.service.gov.uk/components/table/) [Typography on m2.material.io](https://m2.material.io/design/typography/understanding-typography.html)

#### UI 7. Two fonts at most

2 on the whole screen, and no third.

- Why: Every extra font is one more voice talking at once. Past two, a page can look thrown together.
- Check it: Find the same letter in a few places, such as a small “a”. Bold doesn’t count. If you find more than two different shapes, there are too many fonts.
- Do this: Use 2 fonts at most on the whole screen: one for headlines, one for everything else. To make something stand out, change its size, or how bold it is. Never add a third font.
- Source: Rule of thumb. It’s on Anthony Hobday’s list of design rules that are safe to follow, and he says to break one if you’ve a good reason. Which font goes where is our own advice. [Safe rules on anthonyhobday.com](https://anthonyhobday.com/sideprojects/saferules/)

### Color

#### UI 8. Color is never the only clue

Turn the screen gray: can you still tell a yes from a no?

- Why: About 1 in 12 men are color-blind, and red and green are the two most often mixed up. If color is the only clue, they miss it.
- Check it: Take a screenshot and make it black and white in your photo app. Can you still tell what’s wrong, what’s fine and what you can tap?
- Do this: Never let color carry the meaning alone. Put a word beside it, or change the shape too, on errors, statuses, charts and links. The screen has to make sense in black and white.
- Source: Standard. It’s in WCAG, the standard for making websites work for everyone, at its lowest level, A. The 1 in 12 comes from the US National Eye Institute. [Use of color on w3.org](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) [Color blindness on nei.nih.gov](https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/color-blindness)

#### UI 9. One color, one job

If it’s your button color, you can tap it.

- Why: A headline or a price in your button color looks like one more thing to tap. That’s confusing, and the real button is harder to pick out.
- Check it: Tap everything on the screen that’s in your button color. If something does nothing, give it another color.
- Do this: Keep one color for the things people can tap: buttons, links and switches. Never use it, or one close to it, on headings, dates, prices or anything else that does nothing when tapped. If a page has light and dark parts, pick one color for each, and underline links.
- Source: Guideline. Apple’s guide for people who make apps says it’s confusing when text you can’t tap has the color of something you can. Picking one color for the light parts and one for the dark is our own advice, and so is underlining links. [Color on developer.apple.com](https://developer.apple.com/design/human-interface-guidelines/color)

#### UI 10. Words you can read on any photo

Behind white text, a black layer at 54% passes on any photo.

- Why: A photo has bright spots and dark ones, so words that read fine on one part vanish on another. The next photo you put up will have its bright spots somewhere else.
- Check it: Put the brightest photo you have behind the words, then take two steps back. If any letter fades into it, make the photo darker.
- Do this: Make light words on a photo, even big ones, reach at least 4.5 to 1 against its brightest spot. To pass on any photo, use pure white text and put a black layer at 54% or more between the photo and the words.
- Source: Standard. The 4.5 to 1 is in WCAG, the standard for making websites work for everyone, at level AA. It lets big words go down to 3 to 1, so asking 4.5 of those is ours. The 54% is our own math: pure white words on a pure white photo under that layer come out at 4.6 to 1. The second page shows ways to do it. [Contrast on w3.org](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) [Text over images on nngroup.com](https://www.nngroup.com/articles/text-over-images/)

#### UI 11. No gray text on a colored background

Use a lighter or darker shade of that color.

- Why: Gray works as quiet text on a pale page. On a color it goes dull and faint, and it’s harder to read.
- Check it: Find a card, button or banner with a colored background. If its words are the same gray as the quiet text on the rest of the page, change them.
- Do this: Never put gray text on a colored background. Use a much lighter or much darker shade of the background’s own color, and make sure it reaches at least 4.5 to 1.
- Source: Guideline. Google’s older design guide, no longer kept up, says to skip gray there and use see-through white or black, which picks up a hint of the color behind it. “A lighter or darker shade of that color” is how we put it. [Text legibility on m2.material.io](https://m2.material.io/design/color/text-legibility.html)

### Space

#### UI 12. The main thing shows first

Squint, or blur the screen: does it still stand out?

- Why: If everything is the same size, nothing tells people where to start. They have to read all of it to find the one thing they came for.
- Check it: Half close your eyes until the words go fuzzy. Whatever you can still make out should be the thing people came for.
- Do this: Make the one thing people came to this screen for the biggest and boldest thing on it, and keep everything else quieter. Then blur a screenshot: it should still be the first thing you see.
- Source: Rule of thumb. Designers call it the squint test. Nielsen Norman Group describe it, and say to make what matters most the biggest. [Visual hierarchy on nngroup.com](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)

#### UI 13. More space between groups than inside them

At least double.

- Why: People take things that sit close together as one thing. When every gap is the same, they have to read each line to work out where one part stops and the next one starts.
- Check it: Look from far enough back that you can’t read the words. Can you still count the groups?
- Do this: Put at least twice as much space between groups as there is between the things inside a group. If the lines in a group are 8px apart, leave 16px or more before the next group.
- Source: Rule of thumb. Nielsen Norman Group say to keep a form’s related parts close and leave more room around each group. The “double” is our own number. [White space in forms on nngroup.com](https://www.nngroup.com/articles/form-design-white-space/)

#### UI 14. Gaps from one short list

8, 16, 24, 32, and nothing in between.

- Why: When every gap is a different size, nothing on the screen matches. A short list keeps the spacing the same from page to page.
- Check it: On a screenshot, lay the edge of a piece of paper beside two gaps that should match, and mark the first one on it. Does the second one fit the mark?
- Do this: Take the gaps on a screen from one short list: 8, 16, 24 or 32px, and nothing in between. Go bigger only around main sections and at the sides of the page: 48, 64, 96 or 128px. Use the same size for the same job on every page.
- Source: Guideline. Google lays out Android apps on a grid of 8, with 4 for small things such as icons. It writes “dp”, its word for a pixel that’s the same size on any screen. The list is ours, and so are the bigger sizes and where they go. Having a list matters more than the 8. [Grids and units on developer.android.com](https://developer.android.com/design/ui/mobile/guides/layout-and-content/grids-and-units)

#### UI 15. Everything lines up with something

Count the left edges: fewer is better.

- Why: When things line up, a screen looks tidy and your eye can keep its place. When each one starts somewhere new, there’s no edge to follow.
- Check it: Slide the straight edge of a piece of paper across the screen from left to right. Count each place where words start. Anything lined up on the right, such as a price or a time across from its label, doesn’t count. Every extra place needs a reason.
- Do this: Line up the left edge of everything on the screen with something else, apart from columns of numbers people compare, and short details across from their labels, such as “Time” and “8:20 AM”. Those line up on the right. Use as few left edges as you can. Indent something only to show that it belongs to the thing above it.
- Source: Guideline. Apple says lining things up makes a screen easier to scan, and that people take an indented thing as belonging to the one above it. Counting the edges is our own test, and so is letting numbers and short details line up on the right. [Layout on developer.apple.com](https://developer.apple.com/design/human-interface-guidelines/layout)

#### UI 16. No box inside a box

Take the frame away: if nothing gets harder to read, it didn’t need one.

- Why: One frame sets a message apart. More frames inside it only add lines and take room from the words.
- Check it: Cover one frame’s edges with strips of paper. If the screen is just as easy to follow, that frame can go.
- Do this: Take away any card or frame that only holds words and pictures if it’s inside another one, or if the screen reads just as well without it. Use space instead. Keep buttons, boxes people type in and parts that scroll.
- Source: Rule of thumb. This is OpenAI’s advice for getting better screens out of its AI: start with no cards, and drop one if nothing is lost without its border. “No box inside a box” is our own short way to say it. [Designing frontends on developers.openai.com](https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4)

### Pictures and shapes

#### UI 17. Photos cropped, never stretched

Google’s page checker fails a photo that’s 2px or more out of shape.

- Why: Squash a photo and everything in it changes shape: plates go oval and faces go wide. Google says that can make a page unpleasant to use.
- Check it: Find something in the photo that you know is round: a plate, a glass from above, a wheel. Is it still round? If nothing is, look at a face.
- Do this: Crop photos to fit their space, never stretch or squash them. Keep the main thing in view. If a photo is 2px or more off its true shape on the screen, fix it.
- Source: Guideline. Google’s page about its checker, Lighthouse, says it flags a photo that’s more than a few pixels out. The exact 2 is in the checker’s own code. Cropping as the way to fix it is our advice. [Image shape on developer.chrome.com](https://developer.chrome.com/docs/lighthouse/best-practices/image-aspect-ratio) [The checker’s code on github.com](https://github.com/GoogleChrome/lighthouse/blob/main/core/audits/image-aspect-ratio.js)

#### UI 18. Smaller corners inside bigger ones

The outer corner minus the gap: 30 − 20 = 10.

- Why: When both corners are just as round, the gap between them swells at the bend, and the button looks like it came from somewhere else.
- Check it: Find a button or picture near the round corner of a card. Follow the gap between them round the bend with your eye. If it gets fatter or thinner there, the corners don’t match.
- Do this: When one rounded box sits inside another, make the inside corner the outside corner minus the gap between them. In a card with 24px corners, a button 16px from the edge gets 8px corners. If the gap is as big as the corner or bigger, they don’t have to match. Just don’t make the inside corner the rounder one.
- Source: Rule of thumb. It’s one designer’s advice, not a standard. The 30, 20 and 10 are his example. The 24, 16 and 8 are ours, and so is what to do when the gap is as big as the corner or bigger. [Safe rules on anthonyhobday.com](https://anthonyhobday.com/sideprojects/saferules/)

#### UI 19. One icon family

One set, matching side by side, no emoji.

- Why: Icons that don’t match look borrowed. The heavy ones stand out from the rest, even when they matter no more.
- Check it: Look at the icons that sit side by side and squint. Does one look bigger, darker or more colorful than the rest? It’s from another family.
- Do this: Take every icon from one icon set. Icons that sit together get the same size and line thickness. Never mix solid icons with outlined ones, and never use an emoji as an icon.
- Source: Guideline. Apple’s design guide asks for a consistent size, line thickness and level of detail across an app’s icons. It doesn’t mention emoji. Leaving them out is our own rule. [Icons on developer.apple.com](https://developer.apple.com/design/human-interface-guidelines/icons)

### Buttons and forms

#### UI 20. One main button

One on each screen.

- Why: When every button shouts, none of them stands out, and people have to read them all to find the one they came for.
- Check it: Count the solid buttons on the screen. The same one on every row of a list counts once. If there’s more than one, pick the one most people came for and make the rest quieter.
- Do this: Give each screen one main button, a solid one, for what most people came to do. Make every other button an outline or a plain link. The same button on every row of a list counts as one.
- Source: Guideline. The UK government’s design system says to avoid having more than one on a page. Apple allows one or two. Making the rest outlines or links is our own way to do it, and so is counting the same button on every row as one. [Button on design-system.service.gov.uk](https://design-system.service.gov.uk/components/button/) [Buttons on developer.apple.com](https://developer.apple.com/design/human-interface-guidelines/buttons)

#### UI 21. Buttons a thumb can hit

At least 44px tall and wide.

- Why: Small buttons are easy to miss. When they touch, a miss can land on the one next door: you go to edit a sandwich and remove it.
- Check it: Hold your phone in one hand and tap each button with your thumb, at normal speed. If you slow down to aim, or hit the wrong one, it’s too small or too close.
- Do this: Make everything people tap at least 44px tall and 44px wide, except a link inside a sentence. Leave at least 8px between one and the next, though rows in a list and days in a calendar may touch if each is at least 44px tall. Where there’s truly no room, never go under 24px.
- Source: Guideline. Apple asks for at least 44 by 44 points, its own unit, which we count as 44px on a web page. The 24 is from WCAG, the standard for making websites work for everyone, at level AA. It lets off links in a sentence, and smaller ones with enough space round them. The 8 is ours, and so is letting rows and days touch. [Buttons on developer.apple.com](https://developer.apple.com/design/human-interface-guidelines/buttons) [Target size on w3.org](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)

#### UI 22. Labels that stay put

Above the box, not as gray text inside it.

- Why: With the label inside the box, your first letter wipes it out. Look over the form before you send it, and nothing says what each box was asking for.
- Check it: Fill in the whole form, then hand it to someone else. Can they tell you what every answer is for?
- Do this: Put a label above every box people fill in, and keep it in view while they type and after. Never use placeholder text, the gray words inside a box, as the label.
- Source: Guideline. The UK government’s design system puts labels above the box. It says not to use placeholder text in their place, because it’s gone once you type. [Text input on design-system.service.gov.uk](https://design-system.service.gov.uk/components/text-input/)

#### UI 23. A word with every icon

In one small test, people guessed right 88% of the time with a word, and 60% without.

- Why: The same icon can mean different things in different apps. When people aren’t sure what one does, they may never tap it.
- Check it: Find every icon with no word by it. Ask someone who’s never used the app what each one does. One wrong guess and it needs a word.
- Do this: Put a short word or two beside or under every icon, and keep it showing all the time, not only when a mouse is over it. A plus or minus button can go without.
- Source: Study. UserTesting, a research company, watched 35 people use icons in phone apps. The numbers are how often they could say what a tap would do. Nielsen Norman Group, which studies how people use websites and apps, says to put a word with every icon too. Letting plus and minus go without is our own call. [Icon study by usertesting.com, on web.archive.org](https://web.archive.org/web/2023/https://www.usertesting.com/blog/user-friendly-ui-icons) [Icon usability on nngroup.com](https://www.nngroup.com/articles/icon-usability/)

### Phones and movement

#### UI 24. Nothing scrolls sideways

It fits a screen 320px wide.

- Why: If a page is wider than the screen, people have to push it back and forth to read it. It’s hard work, and they lose their place. It also hits anyone who zooms in to read.
- Check it: Find the smallest phone you can. On each page, put a finger down and drag left. If the page slides over, something on it is too wide.
- Do this: Make every page fit a screen 320px wide with no sideways scrolling. Shrink, wrap or stack whatever doesn’t fit. If a map, a big table or a row of cards has to scroll sideways, put it in a box that scrolls by itself, so the page stays still.
- Source: Standard. It’s in WCAG, the standard for making websites work for everyone, at level AA. It lets off things that need the width, such as maps and tables of data, and a row of cards can slide if each card fits. Getting a short price list to fit anyway is our own advice. [Reflow on w3.org](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)

#### UI 25. Nothing jumps while it loads

A shift score of 0.1 or less.

- Why: When a page moves as it loads, people lose their place or tap the wrong thing. The shift score is how much of the screen a jump touches, times how far things move. If nothing moves, it’s 0.
- Check it: Open your page on a phone, away from the wifi, and hold a finger just above the main button. Watch until it’s all there. If the button moves, that’s a jump.
- Do this: Keep the page still while it loads: a layout shift score (CLS) of 0.1 or less. Save the right amount of room for every photo, ad, banner and video before it arrives, and never add anything above what’s already on the screen unless someone tapped for it.
- Source: Guideline. Google calls 0.1 or less good and anything over 0.25 poor. If a page jumps a few times in a row, the scores add up. A move that comes right after someone’s own tap doesn’t count. [Cumulative Layout Shift on web.dev](https://web.dev/articles/cls)

#### UI 26. Movement that’s quick

Between 0.1 and 0.4 seconds.

- Why: Movement shows people what changed. But they see the same menu slide in again and again, and a slow one makes them wait every time. Big movements can also make some people dizzy.
- Check it: Tap a menu and say “one” out loud. It should be open before you’ve finished the word. If you’re waiting for it, it’s too slow.
- Do this: If something can just change at once, let it. When it moves, keep it between 0.1 and 0.4 seconds: about 0.1 for a small switch, 0.2 to 0.3 for a menu or a pop-up. If someone has asked their phone or computer for less movement, show the change with no movement at all.
- Source: Rule of thumb. Nielsen Norman Group gives 0.1 to 0.4 seconds for most movement, and says to take it out for people who’ve asked for less. Google’s older guide says that on a phone, more than 0.4 may feel too slow. Letting things change at once is our own advice, and saying “one” is our own test. [Animation duration on nngroup.com](https://www.nngroup.com/articles/animation-duration/) [Duration and easing on m1.material.io](https://m1.material.io/motion/duration-easing.html)

## UX: does it make sense?

### What we notice

#### UX 1. Law of Proximity

Put two things close and people read them as a pair.

- When it matters: Forms, menus, price lists: anywhere a word belongs to the thing beside it.
- Broken when: The space between groups is the same as the space inside them, or a button sits nearer to the wrong thing than the right one.
- Do this: Pull what belongs together close, and leave clearly more room between one group and the next. Fix the spacing before you add lines or boxes.
- Source: Gestalt psychologists in Germany described this kind of grouping about a century ago. [Law of Proximity on lawsofux.com](https://lawsofux.com/law-of-proximity/)

#### UX 2. Law of Common Region

A box around a few things turns them into one group.

- When it matters: Spacing alone isn’t enough, because the screen is busy or the groups sit close together.
- Broken when: Related things float loose on the page, or everything has a box, so the boxes no longer say anything.
- Do this: Put one outline or one patch of background around the things that belong together. Save it for groups that matter.
- Source: Stephen Palmer, a vision scientist, added this one to the older grouping rules in 1992. [Law of Common Region on lawsofux.com](https://lawsofux.com/law-of-common-region/)

#### UX 3. Law of Similarity

Things that look alike get treated alike.

- When it matters: Buttons, links, tags and prices: anything that shows up more than once.
- Broken when: The same job looks different from place to place, or plain text is dressed up like something you can tap.
- Do this: Pick one look for each job and keep it everywhere. If it can’t be tapped, don’t let it look as if it can.
- Source: Another of the grouping rules from the Gestalt psychologists, early in the 1900s. [Law of Similarity on lawsofux.com](https://lawsofux.com/law-of-similarity/)

#### UX 4. Law of Uniform Connectedness

Draw a line between two things and nobody doubts they go together.

- When it matters: Brackets, steps, timelines and family trees, where the link between things is the whole message.
- Broken when: People have to work out from position alone what leads to what.
- Do this: Join the things that relate with a line, an arrow or one shared shape. A link you can see beats a link you have to guess.
- Source: Stephen Palmer and Irvin Rock made the case for it in 1994. [Law of Uniform Connectedness on lawsofux.com](https://lawsofux.com/law-of-uniform-connectedness/)

#### UX 5. Law of Prägnanz

The eye boils every shape down to something plain, so start plain.

- When it matters: Logos, icons, charts and layouts that have to be understood in a glance.
- Broken when: You need to study it to know what it is, or it only works at the size it was drawn.
- Do this: Take away detail until taking away one more thing would break it. Then look at it small, from across the room.
- Source: It grew from Max Wertheimer’s 1910 insight, watching railroad lights that only seemed to move. [Law of Prägnanz on lawsofux.com](https://lawsofux.com/law-of-pr%C3%A4gnanz/)

#### UX 6. Law of Closure

Show part of a thing and the mind fills in the rest.

- When it matters: Rows you swipe, pages that scroll, and simple logos and icons.
- Broken when: The screen looks finished when it isn’t, so people can miss the rest.
- Do this: Let the edge cut through the next thing, and show enough of it that people can tell what it is. A thin sliver is easy to miss.
- Source: One of the principles the Gestalt psychologists worked out early in the 1900s. [Principle of closure on nngroup.com](https://www.nngroup.com/articles/principle-closure/)

#### UX 7. Law of Continuity

The eye follows a line, even one that’s only made of dots.

- When it matters: Steps, menus, forms and price lists: anything people should take in from one end to the other.
- Broken when: Things that come one after another don’t line up with each other.
- Do this: Set them along one straight line or one smooth curve. Save the gaps for where one set ends and the next begins.
- Source: Max Wertheimer showed it in 1923 with rows of dots. He called it the factor of direction. [Wertheimer’s paper on yorku.ca](https://psychclassics.yorku.ca/Wertheimer/Forms/forms.htm)

#### UX 8. Von Restorff Effect

The odd one out is the one people remember.

- When it matters: One thing on the screen matters more than the rest: the main button, a warning, your own name in a list.
- Broken when: Several things all fight to stand out, so nothing does.
- Do this: Choose the one thing. Make it different, and keep everything around it calm. Don’t rely on color alone, since some people won’t see it.
- Source: Named for Hedwig von Restorff, a German psychiatrist, and her 1933 memory study. [Von Restorff Effect on lawsofux.com](https://lawsofux.com/von-restorff-effect/)

#### UX 9. Selective Attention

People look for what they came for and filter out the rest.

- When it matters: You have news people need, and they came for something else.
- Broken when: Something important sits in a banner, a side column or anything else shaped like an ad.
- Do this: Put the message on the thing it’s about, at the place people already look. Keep it as plain as the rest of the page.
- Source: Built up from attention studies in the 1950s, by Colin Cherry and Donald Broadbent among others. [Selective Attention on lawsofux.com](https://lawsofux.com/selective-attention/)

#### UX 10. Stroop Effect

When a word and its color disagree, it can slow people down.

- When it matters: Anything that says yes or no: open and closed, paid and unpaid, save and delete.
- Broken when: The word gives one answer and the color gives another, like a “Paid” in red.
- Do this: Make the word, the shape and the color agree. Then look at it in black and white, to check it doesn’t lean on the color.
- Source: J. Ridley Stroop timed it in 1935. Naming 100 colors took 63 seconds, and 110 when each was the ink of a word for another color. [Stroop’s paper on yorku.ca](https://psychclassics.yorku.ca/Stroop/)

#### UX 11. Aesthetic-Usability Effect

People forgive a good-looking screen, and think it works better than it does.

- When it matters: First impressions, and any moment you ask for money or trust.
- Broken when: A screen that works looks careless, so people doubt it. Or a handsome one gets a pass and nobody mentions what’s wrong with it.
- Do this: Line things up and finish the details. Then watch someone use it, because good looks can hide real problems, from you as well.
- Source: Masaaki Kurosu and Kaori Kashimura found it in 1995, testing 26 ATM screens on 252 people. [Aesthetic-Usability Effect on lawsofux.com](https://lawsofux.com/aesthetic-usability-effect/)

### How we choose

#### UX 12. Hick’s Law

Every extra option makes the choice slower.

- When it matters: Speed counts: ordering at a busy bar, a main menu, a screen someone uses in a hurry.
- Broken when: Everything on offer is laid out at once, in no order anyone can see.
- Do this: Sort the choices into a few clear kinds and show those first. Put the usual pick up front. Don’t trim so hard that people can’t tell what’s behind each one.
- Source: Two psychologists measured it: William Hick in Britain in 1952, then Ray Hyman in America in 1953. [Hick’s Law on lawsofux.com](https://lawsofux.com/hicks-law/)

#### UX 13. Choice Overload

Offer too many near-twins and people walk away, or wish they’d picked another.

- When it matters: People have to compare and commit: packages, plans, memberships, rooms.
- Broken when: The options differ by a hair, so people put it off, leave, or book one and keep wondering about the others.
- Do this: Offer a few that are plainly different and line them up on what people care about. If two are nearly the same, drop one.
- Source: Alvin Toffler wrote about “overchoice” in his 1970 book Future Shock. [Choice Overload on lawsofux.com](https://lawsofux.com/choice-overload/)

#### UX 14. Analysis Paralysis

Fear of picking wrong can keep people from picking at all.

- When it matters: Dates, deposits, big orders: anything people might worry about getting wrong.
- Broken when: People keep looking into it and never book, because they’re worried about a wrong pick.
- Do this: Lower the stakes. Let people change their mind, and say so right beside the button. That’s for the fear of a wrong pick. Too many options, or ones too alike, is a different problem: Choice Overload.
- Source: It isn’t a disorder. Cleveland Clinic puts it down to things like fear of failing and chasing the perfect answer. [Analysis paralysis on clevelandclinic.org](https://health.clevelandclinic.org/analysis-paralysis)

#### UX 15. Principle of Least Effort

People take the easy way, so make the easy way the good one.

- When it matters: There are two ways to do something, and you’d both be happier with one of them.
- Broken when: The best choice for everyone is the one with the phone call, the form or the wait.
- Do this: Count the steps to each choice, then cut them from the one that’s best for the customer. Never add steps to the others to hold people back.
- Source: George Kingsley Zipf, a linguist, gave the idea a whole book in 1949. [Principle of least effort on wikipedia.org](https://en.wikipedia.org/wiki/Principle_of_least_effort)

#### UX 16. Cognitive Bias

We all take mental shortcuts, and a screen can use them fairly or not.

- When it matters: Settings that come already chosen, prices shown next to each other, and your own hunches about what customers want.
- Broken when: A screen counts on people not looking closely. Or you only notice the feedback that agrees with you.
- Do this: Set every default to what the customer would choose with full information. Leave paid extras off. And test your own favorite idea as hard as the others.
- Source: Amos Tversky and Daniel Kahneman introduced the idea in 1972. [Cognitive Bias on lawsofux.com](https://lawsofux.com/cognitive-bias/)

#### UX 17. Occam’s Razor

When two designs both do the job, take the one with less in it.

- When it matters: You’re adding something, or choosing between two ways to build it.
- Broken when: Two buttons do one job, or a form asks for things nobody will ever use.
- Do this: Go through the screen piece by piece and ask what would go wrong without it. If the answer is nothing, take it out. Stop when the job would suffer.
- Source: Named after William of Ockham, an English friar and philosopher of the 1300s. [Occam’s Razor on lawsofux.com](https://lawsofux.com/occams-razor/)

#### UX 18. Pareto Principle

Most of the use comes from a few of the features.

- When it matters: Deciding what goes on the first screen, and what to fix first.
- Broken when: The thing people open every day is no bigger than the thing nobody has opened since spring.
- Do this: Find out what people really use. Give those few the most room and the most care, and keep the rest within reach. Often quoted as 80/20, but your own split may differ.
- Source: Named after Vilfredo Pareto, an economist who saw that 20% of Italy’s people owned 80% of its land. [Pareto Principle on lawsofux.com](https://lawsofux.com/pareto-principle/)

#### UX 19. Campbell’s Law

Reward a number and people can end up chasing it, not the thing it stood for.

- When it matters: Bonuses, targets, star ratings, and any number you check every Monday.
- Broken when: The number goes up and the thing you cared about doesn’t.
- Do this: Count something that’s hard to get without doing the job well. Look at more than one number, talk to customers too, and ask how someone could cheat it.
- Source: Donald T. Campbell, an American psychologist, warned in 1976 that school tests lose their value once the score becomes the goal. [Campbell’s law on wikipedia.org](https://en.wikipedia.org/wiki/Campbell%27s_law)

### How we act

#### UX 20. Fitts’s Law

Big and close is quick to hit. Small and far is slow, and easy to miss.

- When it matters: Anything people tap, above all on a phone, one-handed, or in a hurry.
- Broken when: Buttons are tiny, packed together, or a long way from where the thumb already is.
- Do this: Make anything tappable at least as big as a fingertip, 44px tall and wide, with space around it. Put the main button close to where people’s attention already is.
- Source: Paul Fitts, a psychologist, worked it out in 1954 by timing how people move to a target. [Fitts’s Law on lawsofux.com](https://lawsofux.com/fittss-law/)

#### UX 21. Accot-Zhai Steering Law

The longer and thinner the path, the harder it is to stay on it.

- When it matters: Sliders, menus that open out of other menus, and anything people drag.
- Broken when: One small slip off the path and it closes, lets go or sends you back to the start.
- Do this: Make the path short and wide, with some slack around it that people can’t see. For an exact number, add plus and minus buttons or a box to type in.
- Source: Johnny Accot and Shumin Zhai published it in 1997, building on Fitts’s Law. [The steering law on nngroup.com](https://www.nngroup.com/articles/steering-law/)

#### UX 22. Simon Effect

People react faster on the side where the signal is.

- When it matters: Alerts, alarms and anything else people have to react to fast.
- Broken when: The message pops up on one side and the button that answers it is on the other.
- Do this: Put the answer on the same side as the thing that asks for it. It’s about speed and slips. For which switch works which lamp, see Mapping.
- Source: Named after J. R. Simon, who described it with a colleague in 1963. The delay is small, around 35 thousandths of a second, but wrong presses go up too. [Simon task on psytoolkit.org](https://www.psytoolkit.org/experiment-library/simon.html)

#### UX 23. Doherty Threshold

Answer inside 400 milliseconds and people stay with you.

- When it matters: Every tap, every save, every search.
- Broken when: People tap twice because they can’t tell whether the first one took.
- Do this: Show that you heard the tap right away, even when the real work takes longer. If there’s a wait, say what’s happening, and never show progress that isn’t real.
- Source: It grew out of a 1982 IBM paper by Walter Doherty and Arvind Thadhani, which pushed for answers in under a second when two was thought fine. The 400 figure came later. [Doherty Threshold on lawsofux.com](https://lawsofux.com/doherty-threshold/)

#### UX 24. Feedback

After every tap, say what happened.

- When it matters: Orders, payments, bookings, saves: any tap where people would worry if they heard nothing.
- Broken when: The only way to know if it worked is to do it again, or go and ask someone.
- Do this: Say what went through and what comes next, right where they tapped. If it failed, say that too. Doherty Threshold is about how fast you answer. This is about answering at all.
- Source: It’s part of the first of Jakob Nielsen’s ten rules of thumb for screens: keep people informed about what’s going on. [Visibility of system status on nngroup.com](https://www.nngroup.com/articles/visibility-system-status/)

#### UX 25. Postel’s Law

Take what people give you in any sensible form, and tidy it up yourself.

- When it matters: People type things in: phone numbers, dates, card numbers, searches.
- Broken when: Someone gives the right answer and gets scolded for how they wrote it.
- Do this: Accept every reasonable way of writing it, then store and show it one clean way. Ask again only when you truly can’t tell what they meant.
- Source: Jon Postel, an internet pioneer, wrote it around 1980 as advice for how computers should talk to each other. [Postel’s Law on lawsofux.com](https://lawsofux.com/postels-law/)

#### UX 26. Constraints

If a choice can’t work, don’t let people make it.

- When it matters: There’s a firm rule about what can be picked: opening days, sizes in stock, how many fit at a table.
- Broken when: The screen lets people pick something, then tells them off for picking it.
- Do this: Block what can’t work and say why. Only block what truly can’t: if someone’s answer is fine but written oddly, take it, as in Postel’s Law.
- Source: Think of booking a flight: you can’t come home before you leave, so a good calendar won’t let you try. [Helpful constraints on nngroup.com](https://www.nngroup.com/articles/slips/)

#### UX 27. Parkinson’s Law

A job swells to fill whatever time you leave it.

- When it matters: Bookings, sign-ups and any chore people put off.
- Broken when: Nobody knows how long it’ll take, so it drags on or never gets started.
- Do this: Say honestly how long it takes, then make it shorter than people expect. Fill in what you already know and let them correct it. No countdown clocks.
- Source: From the opening line of an essay C. Northcote Parkinson wrote for The Economist in 1955. [Parkinson’s Law on lawsofux.com](https://lawsofux.com/parkinsons-law/)

#### UX 28. Flow

When people are in the groove, stay out of their way.

- When it matters: People are doing something in a rhythm: entering scores, taking orders, counting stock.
- Broken when: You break in with a pop-up, a survey or an “are you sure?” that could have waited.
- Do this: Save as they go, confirm it quietly and bring up the next step. Hold everything else until they’ve finished.
- Source: Mihály Csíkszentmihályi, a psychologist, gave the feeling its name in 1975. [Flow on lawsofux.com](https://lawsofux.com/flow/)

### What we expect

#### UX 29. Jakob’s Law

People learned how the web works on other sites. Match what they know.

- When it matters: Menus, carts, search, sign-in: the parts every site has.
- Broken when: You’ve moved or redrawn something ordinary to look original, and people have to hunt for it.
- Do this: Keep the ordinary parts ordinary, and be original in what you offer. When you must change something people use, let them keep the old way for a while.
- Source: From Jakob Nielsen, who co-founded the Nielsen Norman Group and has studied how people use websites for decades. [Jakob’s Law on lawsofux.com](https://lawsofux.com/jakobs-law/)

#### UX 30. Mental Model

People arrive with a picture of how things work. Speak to that picture.

- When it matters: Naming buttons, laying out steps, writing errors: anywhere your system’s way of working could leak out.
- Broken when: The screen is built around how the software stores things, not how the customer thinks about them.
- Do this: Listen to what customers call things and use those words, in the order they’d do it. Try it on someone who has never seen it.
- Source: Kenneth Craik, a psychologist, set out the idea in his 1943 book The Nature of Explanation. [Mental Model on lawsofux.com](https://lawsofux.com/mental-model/)

#### UX 31. Conceptual Model

Your screen is your chance to explain how the thing works.

- When it matters: Anything with stages or rules people can’t see: holds, deposits, points, waiting lists.
- Broken when: Your staff keep explaining the same thing on the phone, because the screen never does.
- Do this: Show how it works on the spot, in a small picture or a sentence. The Mental Model is what people already believe. This is what your screen tells them.
- Source: Don Norman, who writes about design, made the point in 1986: the designer only gets to talk to people through the product. [Design as Communication on jnd.org](https://jnd.org/design-as-communication/)

#### UX 32. Affordances

What a thing lets you do, whether or not it looks that way.

- When it matters: Phone numbers, addresses, dates, codes: anything someone might want to tap, copy or save.
- Broken when: The thing people need is only a picture, so they have to write it down and type it in again.
- Do this: Ask what people will want to do with each thing, then make it able to do that. Try it on a real phone. Showing that it can is the next job: see Signifiers.
- Source: J. J. Gibson, a psychologist, coined the word. Don Norman brought it into design in his 1988 book, The Psychology of Everyday Things. [Affordances and Design on jnd.org](https://jnd.org/affordances-and-design/)

#### UX 33. Signifiers

The clue that tells people what they can do here.

- When it matters: Anything that swipes, turns over, opens or drags.
- Broken when: It works, but only for people who already know the trick.
- Do this: Give every hidden move a clue you can see: a turned corner, an arrow, a word. Then ask someone new what they think they can do.
- Source: Don Norman, who brought affordances into design, later wrote that what people need from a design is signifiers. [Signifiers, not affordances on jnd.org](https://jnd.org/signifiers-not-affordances/)

#### UX 34. Discoverability

If nobody comes across it, it may as well not be there.

- When it matters: You’ve added something useful, and hardly anyone uses it.
- Broken when: Customers ask for a thing you already have.
- Do this: Put it where people are at the moment they’d want it, not where it fits in your menus. Signifiers help once people are looking at a thing. This is whether they ever see it.
- Source: Finding what you expect to be there is one thing. This is about coming across something you didn’t know was there. [Low discoverability on nngroup.com](https://www.nngroup.com/articles/navigation-ia-tests/)

#### UX 35. Mapping

Lay the controls out like the things they control.

- When it matters: Floor plans, seating charts, light and sound controls: any time a button stands for something in the room.
- Broken when: People try each one to see what it does, or someone has stuck on labels.
- Do this: Draw the real thing, then put each control where its part is. And let up mean more and down mean less.
- Source: Don Norman wrote about it in The Design of Everyday Things. Think of a stove: four burners in a square, and four knobs in a row. [Natural mappings on nngroup.com](https://www.nngroup.com/articles/natural-mappings/)

#### UX 36. Cognitive Dissonance

Two beliefs that clash feel bad, like picking one thing and hearing the other was better.

- When it matters: Just after a big choice, when people are asking themselves if they got it right.
- Broken when: You push the one they turned down, right after they’ve picked.
- Do this: Once they’ve chosen, back them up with a reason that’s true. If the pick really is wrong for them, say so before they pay.
- Source: Leon Festinger set out the theory in 1957. A year before, J. W. Brehm had shown that after a hard choice, people like their pick more and the other one less. [Cognitive dissonance on simplypsychology.org](https://www.simplypsychology.org/cognitive-dissonance.html)

#### UX 37. Paradox of the Active User

Nobody reads the instructions. They just start.

- When it matters: The first few minutes with anything new.
- Broken when: It only makes sense after a tour, a manual or a staff meeting.
- Do this: Let people get going and learn as they go. Put a short hint next to each thing at the moment it’s needed, and make mistakes easy to undo.
- Source: Mary Beth Rosson and John Carroll described it in 1987, after watching new users skip the manuals. [Paradox of the Active User on lawsofux.com](https://lawsofux.com/paradox-of-the-active-user/)

#### UX 38. Tesler’s Law

Some of the work can’t be removed. You only get to pick who does it.

- When it matters: Anything with real complication underneath: taxes, handicaps, schedules, shipping.
- Broken when: The customer has to know what only an expert should, or do math the computer could.
- Do this: Do the hard part once, behind the scenes, so nobody else has to. Let the curious see how it’s worked out, but don’t make it the price of entry.
- Source: From Larry Tesler, a computer scientist at Xerox and then Apple, who put it into words in the 1980s. [Tesler’s Law on lawsofux.com](https://lawsofux.com/teslers-law/)

### What we can hold in mind

#### UX 39. Cognitive Load

Attention runs out, so don’t spend it on clutter.

- When it matters: People are new, rushed, tired, or standing at your door with one hand on the phone.
- Broken when: The facts are on the page, but people have to dig past decoration and side offers to find them.
- Do this: Lead with what people came for, in the order they’d ask. Cut what doesn’t help, and put the rest further down.
- Source: John Sweller developed it in the 1980s while studying how people solve problems. [Cognitive Load on lawsofux.com](https://lawsofux.com/cognitive-load/)

#### UX 40. Working Memory

Once it’s off the screen, it’s soon out of mind.

- When it matters: Anything that takes more than one step, or sends people between two screens.
- Broken when: People go back a page to check what they chose, or reach for a pen.
- Do this: Carry their choices forward and keep them in sight until the job is done. Let the screen do the remembering.
- Source: George Miller, Eugene Galanter and Karl Pribram named it, back when scientists first likened minds to computers. [Working Memory on lawsofux.com](https://lawsofux.com/working-memory/)

#### UX 41. Short-Term Memory

What you’ve just read fades in seconds once your mind is on something else.

- When it matters: Codes, confirmations and error messages: things people read now and need in a minute.
- Broken when: A message leaves on its own, and people are left asking, “What did that say?”
- Do this: Keep it up until it’s been used, and make it easy to find again. This one is about fading. For how much fits, see Miller’s Law. For keeping track of choices from step to step, see Working Memory.
- Source: In 1959, Lloyd and Margaret Peterson gave people three letters, then had them count backwards. After 18 seconds, about nine in ten were gone. [Peterson and Peterson on simplypsychology.org](https://www.simplypsychology.org/peterson-peterson.html)

#### UX 42. Miller’s Law

Most people can juggle only about seven loose things in their head.

- When it matters: People have to carry something in their head: a code, a table number, a price from another page.
- Broken when: You ask people to memorize what you could have shown, filled in or let them copy.
- Do this: Keep codes short, and split long ones into small sets. This is about memory, not menus: people can look over a long list just fine while it’s in front of them.
- Source: From a 1956 paper by George Miller, on the limits of short-term memory. [Miller’s Law on lawsofux.com](https://lawsofux.com/millers-law/)

#### UX 43. Chunking

Break a long run into small sets and it’s easy to take in.

- When it matters: Long numbers, long forms, long pages.
- Broken when: It’s one solid block, and your eye loses its place halfway through.
- Do this: Cut it where people would naturally pause, and give each part a name or a total. Phone numbers have done this forever.
- Source: From the same 1956 paper by George Miller that gave us the number seven. [Chunking on lawsofux.com](https://lawsofux.com/chunking/)

#### UX 44. Serial Position Effect

The first and last things stick. The middle fades.

- When it matters: Menus, lists of benefits, and any row of things where order is up to you.
- Broken when: Your best item sits in the middle because that’s where it landed.
- Do this: Give the first and last spots to the two things you most need people to find. Let the middle hold what they can afford to forget.
- Source: Named by Hermann Ebbinghaus, a German psychologist who ran memory tests on himself in the 1800s. [Serial Position Effect on lawsofux.com](https://lawsofux.com/serial-position-effect/)

### What keeps us going

#### UX 45. Goal-Gradient Effect

The closer the finish line, the harder people push.

- When it matters: Loyalty cards, seasons, long forms, setting up an account.
- Broken when: You count what people have done but never say how much is left.
- Do this: Show the finish line and the real distance to it. Never pad the count to make people feel closer than they are.
- Source: Clark Hull proposed it in 1932, then watched rats run faster as they got nearer the food. [Goal-Gradient Effect on lawsofux.com](https://lawsofux.com/goal-gradient-effect/)

#### UX 46. Zeigarnik Effect

Unfinished things stay on people’s minds.

- When it matters: People get interrupted, which is most of the time.
- Broken when: Half-done work vanishes, or it’s saved somewhere nobody would think to look.
- Do this: Save it, show it first thing next time, and drop people back at the exact spot. Let them throw it away too. Don’t nag.
- Source: Bluma Zeigarnik, a Soviet psychologist, found it in the 1920s by comparing memory for finished and unfinished tasks. [Zeigarnik Effect on lawsofux.com](https://lawsofux.com/zeigarnik-effect/)

#### UX 47. Peak-End Rule

People judge the whole thing by its strongest moment and its last one.

- When it matters: The last screen of anything, and the best or worst moment along the way.
- Broken when: A smooth order ends on a dead page, or one bad moment sours an otherwise good night.
- Do this: Find the high point and the ending, and put your best work there. Find the worst moment too, and fix it first.
- Source: Daniel Kahneman and colleagues showed it in 1993, with people holding a hand in cold water. [Peak-End Rule on lawsofux.com](https://lawsofux.com/peak-end-rule/)

### How to find out

#### UX 48. User Interview

Sit down with one customer and get them telling you what happened.

- What it is: You talk to one person at a time about something they’ve really done: the last party they booked, the last round they played. You ask, they tell the story, and you dig into the parts that surprise you. It shows you what people care about and why. It doesn’t prove what they do, because memory is patchy and people like to look good.
- Know what you’re after: Write down the few things you need to learn, and try your questions on a friend. “Find out about customers” is too loose to help.
- Ask someone who’s just done it: Try, “Can I buy you lunch and hear about the party you booked?” See one person at a time, for about an hour.
- Ask about one real time: “Talk me through your last booking” gets you a story. “Was the form confusing?” puts words in their mouth.
- Say less than you want to: Nod, wait, then try “go on” or “why did that matter?” Don’t cut in, even if you’re sure what’s coming.
- Then sort what you heard: Write it down the same day, in their words. Keep seeing people until you hear nothing new, then use Affinity Mapping to find what they share.
- Source: The full guide, with sample questions and ways to settle someone’s nerves. [User interviews on nngroup.com](https://www.nngroup.com/articles/user-interviews/)

#### UX 49. Contextual Inquiry

Go where the work gets done, watch, and ask why as it happens.

- What it is: You go to where someone really does a job, and watch them do it. It can be a customer planning a party at home, or your own staff behind the bar. When they do something you don’t follow, you ask. People stop noticing their own habits, so you see things they’d never think to tell you. It’s best for jobs with a lot of steps, and more than you need for one simple form.
- Visit a few who know the job: Pick customers or staff who really do it, not their boss. Say what it’s for, ask for an hour or two, and offer a thank-you.
- Be the new hire: Say, “Work the way you always do. I’m new to this, so I’ll butt in with beginner’s questions, unless it’s a bad moment.”
- Look for the workarounds: A note stuck to the screen, a second app open, Save pressed again and again. Ask what each one is for.
- Check it before you go: Tell them how you think the job works, and let them put you right.
- Write it up the same day: Put down what you saw and heard while it’s fresh, one thing to a note. Then sort the notes with Affinity Mapping.
- Source: Hugh Beyer and Karen Holtzblatt came up with it, because people struggle to explain a job when they aren’t doing it. [Contextual inquiry on nngroup.com](https://www.nngroup.com/articles/contextual-inquiry/)

#### UX 50. UX Survey

Send everyone the same few questions, and keep it short.

- What it is: A survey asks many people the same thing and brings the answers back in writing. Questions with set answers let you count. Open questions, where people type what they like, tell you things you hadn’t thought to ask about. Read the results as what those people say, not as proof of what every customer thinks.
- Keep it short, big question first: The fewer you ask, the more people answer, and some quit halfway. Twenty is too many. Cut any you wouldn’t act on.
- Don’t hint at the answer: “How did your last visit go?” is fair. “What went wrong?” isn’t. Offer “doesn’t apply to me” too, or people will make something up.
- Send it while it’s fresh: Email or text customers who’ve just been in, with a link from a ready-made survey tool. Say what it’s for, and offer a drink.
- Try it on one person first: Watch a customer fill it in, thinking out loud. Fix what trips them up, try it on another, and only then send it.
- Count, then read: Add up the set answers. Then read every written one and look for what keeps coming up. If there are a lot, use Affinity Mapping.
- Source: There are 28 tips here, and you don’t need to be a survey expert to use them. [Better surveys on nngroup.com](https://www.nngroup.com/articles/qualitative-surveys/)

#### UX 51. User Personas

Boil down what you learned into one made-up customer you can picture.

- What it is: A persona is a made-up person who stands for a real group of your customers. Give her a name, say Ruth, and a face, a job to get done and something to worry about. Then nobody argues about “the user”. You all ask what would help Ruth. She only works if she’s built from real people. Make her up from nothing and she’ll just agree with you.
- Start with real people: Interview customers first, then put the ones who want the same thing together. Each group that matters can become a persona.
- Keep what changes a decision: She books on her phone? That changes the screen, so it stays. Her star sign doesn’t, so it goes.
- Stop at a few: If two of them are nearly the same, merge them. You’re trying not to design for everybody at once.
- Hand her to your AI: Paste her in and ask, “What would Ruth do on this screen, step by step?” It’s a good first look, but it doesn’t replace watching real people.
- Source: How to build one, what to put on it and what to leave off. [Personas on nngroup.com](https://www.nngroup.com/articles/persona/)

#### UX 52. Affinity Mapping

Put each thing you heard on its own note, then group the ones that match.

- What it is: You’ve talked to people, and now you have pages of scribbles. Write each thing you heard on its own sticky note, put them all on a wall, and move them around until the ones that say the same thing sit together. Then give each group a name. Now the whole team can see the pattern, not only the person who was in the room.
- Write alone, sort together: Get a few of your team in and read out what you heard. Give everyone five or ten quiet minutes to write their own notes, so the loudest voice doesn’t steer it.
- Group first, name later: Put notes side by side because they match, then ask what the group is about. Names picked early get in the way.
- Keep the odd ones: A note that fits nowhere still counts. Don’t squash it into a group to be tidy.
- End with a job for someone: Vote on the group that matters most, decide what happens next, and make it one person’s job.
- Source: The three steps, with pictures, and what to do when people disagree. [Affinity diagrams on nngroup.com](https://www.nngroup.com/articles/affinity-diagram/)

#### UX 53. Journey Mapping

Lay out everything a customer goes through, and how each step felt.

- What it is: Pick one customer and one thing they want done, such as booking a party. Write the stages from left to right, from first finding you to the day itself. Under each one, put what happened, how they felt and what they were thinking. You’ll see where it goes wrong, including the parts between the screens that nobody was looking after.
- One person, one goal: Someone planning a party and someone after a quick beer have different days. Give each their own map.
- Use what people told you: Fill it in from interviews, in the customer’s own words. If you’re guessing at a step, mark it as a guess.
- Follow them off the screen: Put in the phone call, the parking lot and the wait for an answer. They’re part of it too.
- Finish with the fix: At the lowest point, write what you’ll change, who’ll do it and how you’ll know it worked.
- Source: What goes on a map, and how it differs from the other charts it gets mixed up with. [Journey maps on nngroup.com](https://www.nngroup.com/articles/journey-mapping-101/)

#### UX 54. Card Sorting

Let customers group the pages of your site or app their way, before you build it.

- What it is: Write each page of your site or app, or each thing people look for on it, on its own card. Give someone the whole pack and ask them to put together what belongs together. Then ask what they’d call each pile. You’ll learn where they expect to find things, and why, which may not be where you’d have put them.
- Use 30 to 50 cards: Not that many pages? Add the things on them: what you sell, what you offer, what people ask. Many more and people tire.
- Don’t repeat a word: If three cards say “party”, they’ll land in one pile because of the word. Name them apart.
- Ask at least 15 people: Pick customers, or people like them. Time a friend doing it first, so you can say how long it takes, and offer a drink for it.
- Ask why, then ask for names: Have them think out loud as they sort. Once the piles are done, ask what each is called. It’s a clue, not the final wording.
- Look for the same reasons: Take a photo of each person’s piles and note what they said. When people group the same cards for the same reason, that’s a strong hint they belong together, not proof.
- Source: Includes a script to read out before you start, and what to ask at the end. [Card sorting on nngroup.com](https://www.nngroup.com/articles/card-sorting-definition/)

#### UX 55. Design Principles

Turn what you found out into the few rules every screen has to follow.

- What it is: This one is different: it’s what you do with what you found out. Look at what people need and why they choose you, and write down the few things your app will always put first. Then, when two good ideas pull in different directions, a rule settles it and you don’t have the same argument every week.
- Pick a side: “Easy to use” settles nothing. “A clear price beats a fast sign-up” does, because it says which one wins.
- Say why it helps the customer: Add a line under each rule on what it does for them. If you can’t think of one, drop the rule.
- Keep it to a handful: Get to ten and people start forgetting them. Make sure no two of them clash.
- Put them to work: Paste them into every brief you give your AI. When you turn an idea down, say which rule did it.
- Source: Four steps for writing your own, with a real one to look at. [Design principles on nngroup.com](https://www.nngroup.com/articles/design-principles/)

#### UX 56. Usability Test

Give someone a real job to do on your screen, then watch where they go wrong.

- What it is: You hand someone your app and a job to do with it, such as moving a booking to Friday. Then you watch where they stop, guess and go wrong. It’s the screen that’s being tested, not the person. You know where everything is, so you can’t see what’s confusing. The people it’s for can show you.
- Start with five people: Five of the same kind of customer will turn up most of the common problems, and you can see all five in a day.
- Make it easy to say yes: Ask people who’d really use it. Try it on a friend, so you can say how long it takes, and offer a free round or a bar tab.
- Give the goal, not the steps: “Move your booking to Friday” is a job. “Tap Manage, then pick a day” gives the answer away.
- Listen, and don’t steer: Ask them to think out loud. If the job isn’t clear, explain the job, but don’t point, hint or explain the screen.
- Fix it, then test again: After each person, write down where they got stuck. Start with what stopped the most people, fix it, and try it on a few more.
- Source: A simple one can take as little as three days, once you’ve learned how and have people lined up: plan it, run it, then decide what to fix. [Usability testing on nngroup.com](https://www.nngroup.com/articles/usability-testing-101/)
