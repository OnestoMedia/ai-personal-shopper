---
name: style-interview
description: Interview the user about their clothes and style, and write me/style.md and me/key-pieces.json. Use for 'find my style', 'style interview', or when me/style.md is missing.
---

# Style interview

Goal: a style on one page that you can shop with.

1. If `me/style.md` exists, read it and ask only about what is missing or old.
2. Ask **one question at a time**, about ten in total. Skip what you already know. Offer a guess when that is easier to answer ("T-shirt, jeans, sneakers most days?").
   - Daily life: work, free time, going out, climate
   - What they wear on a normal day, and the outfit they feel best in
   - What they never want to wear
   - Fit: loose, regular, close. What they like to show or hide, if they want to say
   - Colors they reach for
   - Sizes per type, and brands that run large or small
   - Fabrics that itch, feel warm or need too much care
   - Budget per year or per list, and a maximum per type
   - Shops, online or in store, returns
   - A person, brand or board whose style they like
3. Play back what you heard in five lines and ask what is wrong.
4. Write `me/style.md` from `templates/style.md`. Leave a part empty when you do not know it. Under **Never**, put only what they said themselves.
5. Propose 8 to 15 key pieces that fit this style, each with a reason. After their yes, write them to `me/key-pieces.json` in the format of `templates/key-pieces.json`. Use plain, single words for type and color, and list every word that would be fine: `["boxy", "loose", "relaxed"]` for a loose fit, `["pants", "trousers", "chinos"]` for a type. The gap check compares these words exactly. Leave `fit` and `material` empty unless they matter.
6. Next step: `/style-examples`.
