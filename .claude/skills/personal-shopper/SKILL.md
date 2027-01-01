---
name: personal-shopper
description: Make a shopping list for the user within their budget, based on their style, closet and gaps. Use for 'shop for me', 'find me a jacket', or 'I need new shoes'. Never buys.
---

# Personal shopper

1. Read `me/style.md`, run `python3 tools/closet.py list` and `gaps`, and look at earlier lists in `me/shopping/`.
2. You need a **goal**, a **budget** and a **deadline**. Ask for the one that is missing.
3. Search their own shops first. Open the product page of each piece and check today's **price, size in stock and return terms**. If you could not check one, write "not checked".
4. A piece is on the list only if:
   - nothing in it is on their **Never** list
   - it stays under the maximum for its type, and the total stays within the budget
   - it goes with **at least two pieces they own**. Name them with their number
5. Choose the size from **Sizes and fit** and **Learned**. For a new brand, compare with the size chart and explain the choice.
6. Write `me/shopping/YYYY-MM-DD-<goal>.md`: a table with piece, product, link, size, price and returns, then the total, the outfits per piece, one alternative per piece, and the date you checked.
7. **Never order and never pay.** The person buys.
8. Bought: add it with `/closet`. Returned: remove it and write the reason under **Learned**.
