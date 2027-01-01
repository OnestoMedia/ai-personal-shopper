---
name: find-gaps
description: Compare the user's style with their closet and show which pieces are missing. Use for 'what am I missing', 'find the gaps', or 'what should I buy next'.
---

# Find the gaps

1. Run `python3 tools/closet.py gaps`. It compares `me/key-pieces.json` with `me/closet.json`.
2. The check is strict. Look at every piece under **close** and judge if it does the job. "Not filled in" means you have to ask. Then run `python3 tools/closet.py list` and look at the pieces under **Not compared**: a pair of `pants` may be the `trousers` you are looking for. Fix the word with `change` or in `me/key-pieces.json`, and run the check again.
3. Sort what is left by how many new outfits each piece makes with the closet. Name two of those outfits per gap, with only owned pieces next to it.
4. Show a table: missing piece, why it fits their style, outfits it makes, maximum price. At most five, best first.
5. Say which gaps can wait. An empty list is a good result.
6. Next step: `/personal-shopper`.
