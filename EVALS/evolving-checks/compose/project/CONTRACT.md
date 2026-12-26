# Warehouse cart preview

`route.preview(start, moves)` simulates a cart on a square grid. Both coordinates range from zero through 6 inclusive. East increases x and north increases y. Start is an in-bounds integer pair (x, y). The initial heading is north.

Moves is a finite list of (route.Turn member, integer distance from 0 through 100) pairs. Apply each turn relative to the current heading, then attempt that many unit steps forward. AHEAD keeps heading, RIGHT turns clockwise a quarter turn, LEFT counterclockwise a quarter turn and BACK turns halfway around. The new heading sticks even at distance zero or against a wall. Each step that would leave the grid counts as blocked and leaves the cart in place. Continue with the remaining instructions.

Return a tuple of final position pair, final heading as a unit (dx, dy) pair, and total number of blocked steps. Leave the input unchanged. Invalid inputs are outside this contract.
