# AI personal shopper

Build your own personal shopper with Claude Code. It learns your style, knows your closet, finds what is missing and makes a shopping list. You do the buying.

This is an English version of the setup I use myself, without my own data. My closet photos live in a separate app, see the end of this page.

## What you need

- [Claude Code](https://code.claude.com/docs). It needs a paid Claude plan or API credits, the free plan does not include it
- [Git](https://git-scm.com/downloads), or use the green **Code** button and **Download ZIP**
- Python 3.9 or newer (nothing else to install)

## Start

```
git clone https://github.com/OnestoMedia/ai-personal-shopper.git ai-personal-shopper
cd ai-personal-shopper
claude
```

Then type these one at a time:

| Step | Type this | What you get |
|---|---|---|
| 1 | `/style-interview` | Claude asks about your clothes, sizes, budget and what you never wear. It writes `me/style.md` |
| 2 | `/style-examples` | Put 8 to 12 photos of outfits you like in `me/examples/` (JPG or PNG, screenshots are fine). Claude finds the pattern and adds it to your style |
| 3 | `/closet` | Your closet as a list. Type it out, or paste old order emails |
| 4 | `/outfits` | Outfits from clothes you already own |
| 5 | `/find-gaps` | The pieces your style needs and your closet does not have |
| 6 | `/personal-shopper` | A shopping list within your budget. Each piece has to go with at least two things you own |

Photos on your phone? Send them to your computer with AirDrop, a cloud folder or email, and drag them into `me/examples/`.

Want to look around first? [`example/`](example/) holds the files of Sam, a person who does not exist.

## The rules Claude follows

1. It never orders and never pays.
2. Your name, address, body measurements and photos do not go into a web search. A clothing size can, when a shop filter needs it.
3. No scores for your face or body.
4. A bargain that does not fit your style is not on the list.

You can change them in [`CLAUDE.md`](CLAUDE.md).

Many shops block automated visits. Claude then uses search results and tells you what it could not check, so look at the price, size and returns yourself before you order.

## Your data

Git ignores what Claude writes in `me/`, so it does not end up in a commit by accident. Claude Code does send what it reads to Anthropic to answer you, photos included. Leave out anything you do not want to share.

## Want photos of your closet on your phone?

I use [Wardrowbe](https://github.com/Anyesh/wardrowbe) by Anish S. for that. It is a separate open source app (MIT) that you host yourself. You do not need it here. See [`docs/wardrowbe.md`](docs/wardrowbe.md).

## License

MIT. Made by Nick van der Blom, [nickvanderblom.com](https://nickvanderblom.com).
