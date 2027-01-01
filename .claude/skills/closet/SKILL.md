---
name: closet
description: Put the user's clothes in me/closet.json from a typed list, photos or order emails. Use for 'add this to my closet', 'I bought', 'I returned', or 'what do I own'.
---

# Closet

1. Ask for a list in their own words, photos, or pasted order emails. Ten pieces is enough to start.
2. From an order email, take only clothes: name, color, size, brand. Ask if anything was returned.
3. Show what you read as a table. Ask about what you cannot tell, above all color and fit, because the gap check needs them.
4. Add each piece:

   ```
   python3 tools/closet.py add --name "White boxy T-shirt" --type t-shirt --color white --fit boxy --material cotton
   python3 tools/closet.py list
   ```

   Use the same words for type, color and fit as `me/key-pieces.json`. Use `--wish` for something they want but do not own.
5. Returned or given away: `remove <number>`. Something changed: `change <number> --size S`.
6. Write why something was returned under **Learned** in `me/style.md`.
7. Next step: `/outfits` or `/find-gaps`.
