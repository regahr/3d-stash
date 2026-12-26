# Building a website that is one 3D world you scroll through

Learned on [regahalmaruzty.com](https://www.regahalmaruzty.com) (the chick farm, December 2026). Its full source is public:
[`src/farm`](https://github.com/regahr/regahalmaruzty.com/tree/master/src/farm). The small parts any site can use are in
[`kits/scroll-world`](../kits/scroll-world).

## 1. Order of work that paid off

1. **Direction first, one question at a time:** mood, colour, style, movement. Each question shows real rendered pictures and is
   rebuilt on the last answer. No plan before all four are answered.
2. **Movement as pages you can try by hand**, not as text.
3. **A plan with a map** (where every place stands in the world, in units) and small rough tests of the risky parts.
4. **Milestones that are one file you can double-click.** A few stops at a time, looked at on a phone by a person.
5. **Then a copy of the real site**, a private preview, the go, live. Old addresses, share pictures and the CV file still answer.

## 2. Rules that held

- **The page is complete without the 3D.** All words are plain HTML from the server. The 3D is laid over it after the first
  paint. No script, no graphics card, a phone on its side, print: all get the plain page.
- **Everything follows the scroll, down and up.** Only living things (chicks, grass) have their own clock.
- **While somebody reads, the words stand still.** Read first, then move on.
- **A thing is as big as its words.** The words are placed with CSS, the camera is worked out so that the board, TV or paper sits
  exactly behind them.
- **Tall things on phones get a step back** on arrival, so you see the whole thing before you read it.
- **One change of place, hidden:** the room and the field swap only while one plank fills the picture. The colour on both sides
  must be the same.
- **Motion off:** one still view for each stop, a short dark cut between them, nothing moves by itself.

## 3. Traps, and how each was solved

| What the visitor sees | Why | What to do |
|---|---|---|
| A doorway full of chicks turns into a room in one step | Two scenes were switched on and off at one scroll point | Have both there early, with the old one on top. Move the old one away with the scroll, and let the lamps come up with it |
| Birds stick out of the walls | They were pushed aside without a limit | Keep them inside the walls of their house while they move |
| A fully black picture | The camera sank while it was still inside a wall | First clear of the wall sideways, then down. Never both at once |
| Wood fills the screen for too long | The camera flew too close over the wall | As high as the wall still fills the picture from side to side |
| An egg rolls through a wall | Its way began on the other side | Begin its way outside, where it is hidden anyway |
| Words show, fade and show again | They were tied to the tilt of the camera, and the tilt swings past level | Tie words to the scroll place, not only to the camera |
| An egg hops before it opens | Whole and broken egg used a different size for their height | Work out the height from the size it has now |
| An empty house at the end | Its inside belonged to another scene that was already gone | Look at every thing again from the LAST stop, not only from the stop it was made for |
| Only the background, no words, on a slow line | The words come with the 3D, and nobody said so | A loading sign drawn by CSS alone: small while the first words are there, in the middle when somebody scrolled ahead |

## 4. Checks that found things

- **`tools/scan-jumps.mjs`** walks the whole scroll and names jumps and black moments. Compare small areas, never the whole
  picture. Run it on an old version with a known mistake, to see that it finds it.
- **Stills at each stop are not enough.** Every mistake Rega found lay BETWEEN two stops. Take pictures on the way, in small steps, at the
  real window size (a laptop browser is about 1512 x 766, not 1440 x 900).
- **A slow line** (about 1.6 Mbit) on the live site, scrolling before it is ready, and an address that ends in `#work`.
- **Look at the live site again after each deploy**, with the visit counter blocked.
- **What a machine does not see:** things that are wrong but do not jump, like the empty house. A person must scroll through slowly once.

## 5. Weight and speed

- About 0.75 MB on a phone and 1.2 MB on a laptop for the whole world, because nearly everything is made by code, not models.
- Draw each thing once, unseen, one a frame, after the first picture. Otherwise the first visit to a stop stutters.
- A slow machine gets a softer, thinner picture first, then still views. Never a stutter.
- Never more than three flashes a second, also when somebody shakes the scroll (`flash.js`).
