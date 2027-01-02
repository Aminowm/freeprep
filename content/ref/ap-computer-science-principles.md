The exam uses its own simple programming language. This sheet describes it. The index of the first element of a list is **1**.

**Assignment, display, and input**

| instruction | what it does |
|---|---|
| `a ← expression` | calculates the expression and stores a copy of the result in `a` |
| `DISPLAY(expression)` | displays the value, followed by a space |
| `INPUT()` | accepts a value from the user and returns it |

**Arithmetic and random numbers**

| instruction | what it does |
|---|---|
| `a + b`, `a - b`, `a * b`, `a / b` | the four operations; `17 / 5` is 3.4 |
| `a MOD b` | the remainder of the division of `a` by `b`, for `a` ≥ 0 and `b` > 0; `17 MOD 5` is 2. It has the same rank as `*` and `/` |
| `RANDOM(a, b)` | a random whole number from `a` to `b`, both included, each with the same chance |

**Comparisons and Boolean operators**

| instruction | what it does |
|---|---|
| `a = b`, `a ≠ b`, `a > b`, `a < b`, `a ≥ b`, `a ≤ b` | true or false |
| `NOT condition` | true if the condition is false, otherwise false |
| `condition1 AND condition2` | true only if both conditions are true |
| `condition1 OR condition2` | true if at least one condition is true |

**Selection**

```
IF(condition)
{
  first block
}
ELSE
{
  second block
}
```

The first block runs if the condition is true, and the second one runs if it is false. The part with `ELSE` can be left out.

**Loops**

| instruction | what it does |
|---|---|
| `REPEAT n TIMES { block }` | runs the block `n` times |
| `REPEAT UNTIL(condition) { block }` | runs the block until the condition is true; the condition is tested before each pass |
| `FOR EACH item IN aList { block }` | runs the block once for each element, from the first one to the last one |

**Lists**

| instruction | what it does |
|---|---|
| `aList ← [value1, value2, value3]` | makes a new list with these values |
| `aList ← []` | makes an empty list |
| `aList ← bList` | stores a **copy** of `bList` in `aList` |
| `aList[i]` | the element with the index `i` |
| `x ← aList[i]`, `aList[i] ← x` | reads or changes an element |
| `INSERT(aList, i, value)` | puts the value at the index `i`; the elements from there on move one place to the right |
| `APPEND(aList, value)` | adds the value at the end |
| `REMOVE(aList, i)` | removes the element with the index `i`; the elements after it move one place to the left |
| `LENGTH(aList)` | the number of elements |

An index that is less than 1 or greater than the length of the list gives an error, and the program stops.

**Procedures**

```
PROCEDURE name(parameter1, parameter2)
{
  block
  RETURN(expression)
}
```

`name(value1, value2)` calls the procedure. `RETURN` ends the procedure at once and gives back the value.

**Robot**

The robot is a triangle in a grid. It points in the direction in which it moves.

| instruction | what it does |
|---|---|
| `MOVE_FORWARD()` | one square forward; if the square is black or outside the grid, the program stops with an error |
| `ROTATE_RIGHT()`, `ROTATE_LEFT()` | a quarter turn on the spot |
| `CAN_MOVE(direction)` | true if there is an open square next to the robot; the direction is `left`, `right`, `forward`, or `backward` |
