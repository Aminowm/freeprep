## 1.1
A **variable** is a named place for a value. Before the first use it is **declared** with a type: `int count = 5;`

- `int`: whole numbers from `Integer.MIN_VALUE` to `Integer.MAX_VALUE` (about ±2 billion). `double`: numbers with a decimal point. `boolean`: `true` or `false`. These are **primitive** types.
- `String` is a **reference** type: the variable holds the address of an object.
- `=` is an **assignment**. First the right side is calculated, then the value is stored on the left: `x = x + 1;`
- `final` makes a constant: `final int DAYS = 7;`
- `System.out.print` stays on the line, `System.out.println` goes to the next line.
- Inside quotes `\"` is a quote, `\\` is a backslash, and `\n` is a new line.

? To exchange two values a third variable is needed.

```
int temp = a;
a = b;
b = temp;
```

! With a text on the left, `+` joins. `"Sum: " + 2 + 3` is `Sum: 23`, but `2 + 3 + " is the sum"` begins with `5`.
## 1.2
Java calculates `*`, `/`, `%` before `+`, `-`, and it goes from the left to the right when the level is the same. Parentheses come first.

- `int / int` gives an `int`, and the part after the point is cut off: `7 / 2` is `3`. If one side is a `double`, the result is a `double`: `7 / 2.0` is `3.5`.
- `%` gives the **remainder**: `17 % 5` is `2`. `n % 10` is the last digit, and `n / 10` removes it. `n % 2 == 0` means an even number.
- `(int) 3.9` is `3`, and `(double) 7 / 2` is `3.5`. `(int) (x + 0.5)` rounds a positive number.
- `x += 3` means `x = x + 3`, and `x++` adds 1.
- An `int` that becomes too large goes around to the negative numbers (overflow). Division of an `int` by 0 stops the program with an `ArithmeticException`.

? 200 minutes are `200 / 60` = 3 hours and `200 % 60` = 20 minutes.

! `(double) (7 / 2)` is `3.0`. The division inside of the parentheses was finished before the cast.
## 1.3
The characters of a `String` have the indexes `0` to `length() - 1`.

| method | result |
|---|---|
| `s.length()` | number of characters |
| `s.substring(a, b)` | characters from `a` to `b - 1`, so `b - a` characters |
| `s.substring(a)` | from `a` to the end |
| `s.indexOf(t)` | first place of `t`, or `-1` |
| `s.equals(t)` | whether both texts are the same |
| `s.compareTo(t)` | negative if `s` comes before `t`, `0` if they are equal, positive if `s` comes after `t` |

- A `String` is **immutable**: no method changes it. A new text has to be stored: `s = s.substring(1);`
- One letter is `s.substring(i, i + 1)`.

? For `s = "planet"`, `s.substring(1, 4)` is `"lan"`, and `s.indexOf("net")` is `3`.

! Compare texts with `equals`. `==` only checks whether both variables refer to the same object. A wrong index causes a `StringIndexOutOfBoundsException`.
## 1.4
The class `Math` has **static** methods. They are called with the name of the class.

| call | result |
|---|---|
| `Math.abs(x)` | absolute value, `int` or `double` |
| `Math.pow(a, b)` | `a` to the power `b`, a `double` |
| `Math.sqrt(x)` | square root, a `double` |
| `Math.random()` | a `double` from `0.0` up to, but not including, `1.0` |

- A whole random number from `low` to `high`: `(int) (Math.random() * (high - low + 1)) + low`.
- An event with the probability 30%: `Math.random() < 0.3`.

? A die: `(int) (Math.random() * 6) + 1` gives 1, 2, 3, 4, 5, or 6.

! `(int) Math.random() * 6` is always `0`. The cast works on `Math.random()` alone, before the multiplication.
## 1.5
A **class** is a plan, and an **object** is made from it with `new`: `Dog d = new Dog("Rex");`

- The **signature** is the name of a method and the types of its parameters. The **arguments** must fit in number, order, and type. An `int` fits into a `double` parameter, but not the other way around.
- A `void` method does something and returns nothing, so `int x = d.bark();` does not compile for it. A method with another return type gives a value that can be stored or printed.
- Methods of an object are called with a variable: `d.getName()`. Static methods are called with the class: `Math.sqrt(9)`.
- Two variables can refer to the same object. A change through one is seen through the other.

? In `f(g(3))` first `g(3)` is called. Its result is the argument of `f`.

! A variable that holds `null` refers to no object. A call such as `d.getName()` then causes a `NullPointerException`.
## 2.1
A **boolean expression** is `true` or `false`. Comparisons are `==`, `!=`, `<`, `>`, `<=`, `>=`.

- `!a` is true if `a` is false. `a && b` is true if both are true. `a || b` is true if at least one is true. The order is `!`, then `&&`, then `||`.
- **Short circuit**: if `a` is false, `a && b` does not look at `b`. If `a` is true, `a || b` does not look at `b`. So `n != 0 && 10 / n > 2` is safe.

**De Morgan's laws**

| expression | the same |
|---|---|
| `!(a && b)` | `!a || !b` |
| `!(a || b)` | `!a && !b` |
| `!(x > 5)` | `x <= 5` |

? “`x` is between 1 and 10” is `x >= 1 && x <= 10`.

! `1 < x < 10` does not compile. And `x > 1 || x < 10` is true for every number.
## 2.2
`if` runs a block only if its condition is true. `else` runs in the other case.

```
if (score >= 90) {
    grade = "A";
} else if (score >= 80) {
    grade = "B";
} else {
    grade = "C";
}
```

- In a chain with `else if` only the **first** true branch runs. Separate `if` statements are all checked.
- Begin a chain with the strictest condition. If `score >= 80` stood first, nobody would get an A.
- An `else` belongs to the nearest free `if` before it. Braces make the structure clear.
- A `return` inside of an `if` ends the method at once.

? Equality of two texts in a condition: `if (name.equals("Ann"))`.

! Without braces only one statement belongs to the `if`. The next line runs always, even if it is indented.
## 2.3
A `while` loop repeats its body as long as the condition is true. The condition is checked **before** each pass, so the body may run 0 times.

```
int n = 4725;
int sum = 0;
while (n > 0) {
    sum += n % 10;
    n = n / 10;
}
```

- Three things are needed: a starting value, a condition, and a change that leads to the end. If nothing changes, the loop is **infinite**.
- Typical tasks: the digits of a number, repeated division, the greatest common divisor, the first number with a property.
- Write a table with the values after each pass. This is the safest way to trace a loop.

? The loop above adds the digits 5, 2, 7, 4. The result is 18.

! Check the last pass. A loop with `n > 1` in place of `n > 0` loses a digit when `n` becomes 1.
## 2.4
A `for` loop puts start, condition, and step in one line.

```
for (int i = 0; i < n; i++) {
    System.out.print(i + " ");
}
```

- The start runs once. Then: condition, body, step, condition, body, step, and so on.
- `for (int i = a; i < b; i++)` runs `b - a` times, and with `i <= b` it runs `b - a + 1` times.
- All letters of a text: `for (int i = 0; i < s.length(); i++)` with `s.substring(i, i + 1)`.
- Each `for` loop can be written as a `while` loop: the start stands before it, and the step is the last line of the body.

? Sum of all multiples of 3 up to 30: `for (int i = 3; i <= 30; i += 3) { sum += i; }` gives 165.

! The variable of the loop exists only inside of it. To use a result after the loop, declare its variable before the loop.
## 2.5
In **nested loops** the inner loop runs completely in each pass of the outer one.

```
for (int i = 1; i <= 3; i++) {
    for (int j = 1; j <= i; j++) {
        System.out.print("*");
    }
    System.out.println();
}
```

- If the inner loop runs `m` times in each of `n` passes, the body runs `n * m` times.
- If the inner loop depends on `i`, add the numbers: here 1 + 2 + 3 = 6 stars.
- All pairs of different letters or elements: the inner loop begins at `i + 1`.
- The number of executions of a statement (**statement execution count**) shows how the work grows with the size of the data.

? For `i < n` and `j < i`, the body runs 0 + 1 + … + (n − 1) = n(n − 1) / 2 times.

! A counter for each row has to be set to 0 inside of the outer loop, and not before it.
## 3.1
A **constructor** makes an object ready for use. It has the name of the class and no return type.

```
public class Book {
    private String title;
    private int pages;

    public Book(String title, int pages) {
        this.title = title;
        this.pages = pages;
    }
}
```

- **Instance variables** belong to each object. They should be `private`. Without a value they are `0`, `0.0`, `false`, or `null`.
- A class can have several constructors with different parameters. If it has none, Java adds one without parameters.
- `this` means the present object. It is needed if a parameter has the same name as an instance variable.

? `new Book("Dawn", 210)` calls the constructor with two arguments.

! `title = title;` inside of the constructor changes nothing: the parameter is stored in itself. And `public void Book(...)` is a usual method and not a constructor.
## 3.2
A method has a header and a body: `public int getPages() { return pages; }`

- An **accessor** (getter) returns a value and changes nothing. A **mutator** changes the object and is often `void`.
- `return` gives a value back and ends the method. Every possible way through a method that is not `void` must end with a `return`.
- Java copies the arguments (**call by value**). A method cannot change an `int` variable of the caller. But it gets a copy of the address of an object, so it can change this object.
- `toString` returns a text that describes the object. `System.out.println(x)` uses it.
- A precondition says what is true before the call. The method does not have to check it.

? After `void grow(int n) { n = n + 1; }` and `grow(x);` the value of `x` is the same as before.

! Printing is not returning. A method that prints a result cannot be used in a calculation.
## 3.3
The **scope** is the part of a program where a name is known.

- A **local variable** lives only in its block, from its declaration to the closing brace. Parameters live in their method.
- An instance variable is known in all methods of its class.
- If a local variable has the same name as an instance variable, it hides it. `this.name` still means the instance variable.
- `public`: everybody can use it. `private`: only code of the same class can. Keeping data private and giving access through methods is called **encapsulation**.

? `b.pages` does not compile in another class if `pages` is private. `b.getPages()` does.

! A variable that is declared inside of a loop or an `if` is unknown after the closing brace. And `int total = 0;` in a method makes a new local variable: the instance variable `total` stays the same.
## 3.4
**Static** members belong to the class and not to one object.

- There is one copy of a static variable for all objects. It is good for counters and constants: `private static int count = 0;`
- A static method is called with the class: `Shop.getCount()`.
- A static method has no `this`. It cannot use instance variables or call instance methods without an object. An instance method can use both kinds.
- A constructor often changes a static counter, for example to give each object its own number.

```
public Ticket() {
    count++;
    id = count;
}
```

? After three calls of `new Ticket()` the numbers are 1, 2, 3, and `count` is 3 for everybody.

! A number that is different for each object must not be static. Otherwise the last object overwrites the values of all others.
## 4.1
An **array** has a fixed number of elements of one type: `int[] a = new int[5];` or `int[] a = {3, 8, 1};`

- The indexes go from `0` to `a.length - 1`. `length` has no parentheses here.
- New elements are `0`, `0.0`, `false`, or `null`.
- With an index the elements can be read and changed. The **enhanced for loop** `for (int x : a)` only reads them: `x` is a copy.

```
int max = a[0];
for (int i = 1; i < a.length; i++) {
    if (a[i] > max) {
        max = a[i];
    }
}
```

- Neighbors: compare `a[i]` with `a[i + 1]` and stop at `i < a.length - 1`.
- To move all elements to the right, begin at the end. Otherwise values are overwritten.

? The average is `(double) sum / a.length`, calculated after the loop.

! `b = a` does not copy an array. Both names refer to the same elements. An index outside of the array causes an `ArrayIndexOutOfBoundsException`.
## 4.2
An `ArrayList` can grow and shrink. It holds objects, so numbers need `Integer` or `Double`: `ArrayList<Integer> list = new ArrayList<Integer>();`

| method | what it does |
|---|---|
| `size()` | number of elements |
| `add(x)` | puts `x` at the end |
| `add(i, x)` | puts `x` in the place `i`, the later elements move to the right |
| `get(i)` | returns an element |
| `set(i, x)` | replaces an element and returns the old one |
| `remove(i)` | takes an element away and returns it, the later ones move to the left |

- To remove elements in a loop, go from the end to the beginning.

```
for (int i = list.size() - 1; i >= 0; i--) {
    if (list.get(i) < 0) {
        list.remove(i);
    }
}
```

? `[4, 7, 9]` becomes `[4, 5, 7, 9]` after `add(1, 5)`, and then `[4, 5, 7]` after `remove(3)`.

! Going forward, the neighbor of a removed element is skipped. And adding or removing inside of an enhanced `for` loop causes a `ConcurrentModificationException`.
## 4.3
A **two-dimensional array** is an array of rows: `int[][] m = new int[3][4];` has 3 rows and 4 columns.

- `m[r][c]`: first the row, then the column. `m.length` is the number of rows, and `m[0].length` is the number of columns.
- **Row-major order**: the outer loop goes over the rows. **Column-major order**: the outer loop goes over the columns.

```
for (int r = 0; r < m.length; r++) {
    int sum = 0;
    for (int c = 0; c < m[0].length; c++) {
        sum += m[r][c];
    }
    System.out.println(sum);
}
```

- `for (int[] row : m)` gives whole rows, and `for (int x : row)` gives their elements.
- In a square array the diagonal is `m[i][i]`, and the other one is `m[i][m.length - 1 - i]`.

? In `{{1, 2, 3}, {4, 5, 6}}` the element `m[1][0]` is 4, and the sum of the column 2 is 3 + 6 = 9.

! For the sum of a column the row changes, so the loop goes to `m.length`. Mixed limits work for a square array and fail for all others.
## 4.4
**Linear search** checks the elements one by one. It works for any order and needs up to `n` steps.

**Binary search** needs a **sorted** array. It compares with the middle element and goes on in one half. With 1000 elements it needs at most 10 steps.

- **Selection sort**: in each pass the smallest element of the unsorted part is exchanged with the first element of this part. After `k` passes the first `k` elements are in their final places.
- **Insertion sort**: in each pass the next element is put in its place among the sorted ones on the left. It is fast for data that are almost sorted.
- **Merge sort**: the array is divided into halves, both are sorted with recursion, and then they are merged. It is the fastest of the three for large arrays and needs extra memory.

? `5, 2, 9, 1` after the first pass: selection sort gives `1, 2, 9, 5`, and insertion sort gives `2, 5, 9, 1`.

! Binary search in an unsorted array can miss an element that is there.
## 4.5
A **recursive** method calls itself. On the exam you have to trace such methods, not write them.

```
public static int sum(int n) {
    if (n == 0) {
        return 0;
    }
    return n + sum(n - 1);
}
```

- The **base case** returns without a new call. The recursive call must come closer to it.
- Each call has its own parameters and local variables. The last call ends first.
- Code **before** the recursive call runs on the way down, and code **after** it runs on the way back.
- Every recursive method can be written with a loop. Binary search and merge sort are typical examples of recursion.

? `sum(3)` = 3 + `sum(2)` = 3 + 2 + `sum(1)` = 3 + 2 + 1 + `sum(0)` = 6.

! Without a reachable base case the program stops with a `StackOverflowError`.
## 4.6
A `Scanner` reads a text file.

```
public static int total(String name) throws IOException {
    Scanner in = new Scanner(new File(name));
    int sum = 0;
    while (in.hasNext()) {
        sum += in.nextInt();
    }
    in.close();
    return sum;
}
```

- `next()` reads a word, `nextInt()`, `nextDouble()`, and `nextBoolean()` read a value, and `nextLine()` reads to the end of the line. `hasNext()` tells whether something is left.
- `throws IOException` is needed in the header, because the file may be missing.
- `line.split(",")` cuts a text at each comma and returns an array of texts. `Integer.parseInt(t)` and `Double.parseDouble(t)` change a text into a number.
- Look at the data before you trust a result: some values may be missing or marked with a number such as 99, and a sample may be **biased**. Personal data need protection.

? `"Mia,12".split(",")` gives an array with `"Mia"` and `"12"`. `Integer.parseInt(p[1]) + 1` is 13.

! Read in the order of the file. If a word stands where `nextInt()` expects a number, the program stops with an `InputMismatchException`.
