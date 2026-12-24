title: How to solve two-star puzzles
date: 2026-12-24
app: stardoku
tags: guide
summary: Two stars in every row, column and region changes how you solve the board. These are the moves to look for, in the order we try them.
---
In a one-star puzzle, each star clears a whole row and column. With two stars it doesn't, because the row still needs another one. You find most two-star moves by asking how a region can fit both of its stars.

The rules are short. Put two stars in every row, every column and every region. Stars can't touch, even at a corner.

![A two-star board in Stardoku with a hint](/img/stardoku/s4.webp) Every way to fill the glowing region uses the same cell.
![A Stardoku board with number clues](/img/stardoku/s3.webp) A number counts the stars around it.

## Moves to try, in order

1. Find the smallest region and list every pair of its cells that don't touch. If all the pairs share a cell, that cell is a star. The first picture shows this move.
2. Look at the cells just outside the region. If a star in one of them would touch at least one cell of every pair, mark it. The region would have no room left for two.
3. Count the open cells in each row, column and region. If only two are left, both are stars. If a row has one star and one open cell, that cell is the other star.
4. Look at a 2 by 2 block. It can hold only one star, because all four cells touch. If the open cells of a region fit in two such blocks, each block holds one of its stars.
5. When a row, column or region has both stars, mark everything else in it.

## Use rows and regions together

Two rows hold four stars, and so do two regions. If two regions lie entirely inside the same two rows, they use all four. Mark every cell in those rows that belongs to another region. This also works with three regions and three rows, and with columns.

## Boards with numbers

Some boards have number clues. A number tells you how many stars are in the cells around it. A 0 means you can mark all of them. If the open cells around a number equal the number, they're all stars.

## Practise

[Stardoku](/apps/stardoku/) starts with one star per row and moves to two on later boards. If you're new to these puzzles, start with our [one-per-row guide](/news/how-to-solve-cat-puzzles/). **Hint** places a correct star and tells you why it goes there, so you can learn the move.
