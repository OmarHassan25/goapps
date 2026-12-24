title: How to solve cat logic puzzles without guessing
date: 2026-12-24
app: catsdoku
tags: guide
summary: One cat in every row, column and colour, and no two cats touching. We solve a small board step by step, then list the moves that work on bigger ones.
---
Every board in this kind of puzzle has the same rules. Put one cat in every row, every column and every colour. Cats can't touch, even at a corner. You never have to guess, because there's always one cell you can prove.

## A small board, solved

This is level 1 of [Catsdoku](/apps/catsdoku/), with two cats placed and the next one glowing.

![A 4 by 4 Catsdoku board with a hint showing the next cat](/img/catsdoku/s2.webp) Level 1, one move from the third cat.

1. Blue has only one cell, the first in row 3. Its cat goes there.
2. Green has two cells, both in row 1. The first is in the same column as the blue cat, so the green cat goes in the second.
3. Look at row 2. The first two cells are in columns that already have a cat. The third touches the green cat at a corner. Only the fourth is left, so the yellow cat goes there.
4. Row 4 and pink still need a cat. The only column left is the third.

## Moves for bigger boards

- **Mark as you go.** After each cat, mark the rest of its row, column and colour, and the cells around it. Most boards then show you the next cat.
- **Start with the smallest colour.** Fewer cells means fewer places to check.
- **A colour inside one row.** If all of a colour's open cells are in one row, that row's cat must be in that colour. Mark the other cells of the row. The same works for columns.
- **A row inside one colour.** If all of a row's open cells are one colour, mark that colour's cells in the other rows.
- **Cells that block a colour.** If a cat in one cell would rule out every open cell of another colour, mark that cell.
- **Two colours in two rows.** If two colours fit only in the same two rows, they use both. Mark every other colour in those rows.

## When you get stuck

Go back over the last cat you placed and check that you marked all its corners. A missed corner is the most common reason a board seems to have no next move. In Catsdoku you can also tap **Hint**, which places a correct cat and says why it goes there.

If you like this, the same logic works with two pieces per row. Our guide to [two-star puzzles](/news/how-to-solve-two-star-puzzles/) covers that.
