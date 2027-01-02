**String**

| method | what it returns |
|---|---|
| `String(String str)` | a new text with the same characters |
| `int length()` | number of characters |
| `String substring(int from, int to)` | characters from `from` to `to - 1` |
| `String substring(int from)` | characters from `from` to the end |
| `int indexOf(String str)` | index of the first place of `str`, or `-1` |
| `boolean equals(Object other)` | whether both texts are the same |
| `int compareTo(String other)` | negative if this text is first in the alphabet, 0 if equal, positive if it is later |
| `String[] split(String del)` | the parts between the separators `del` |

**Integer and Double**

| member | meaning |
|---|---|
| `Integer.MIN_VALUE`, `Integer.MAX_VALUE` | the smallest and the largest `int` |
| `static int Integer.parseInt(String s)` | the text as an `int` |
| `static double Double.parseDouble(String s)` | the text as a `double` |

**Math**

| method | what it returns |
|---|---|
| `static int abs(int x)`, `static double abs(double x)` | absolute value |
| `static double pow(double base, double exponent)` | `base` to the power `exponent` |
| `static double sqrt(double x)` | square root |
| `static double random()` | from 0.0 up to, but not including, 1.0 |

**ArrayList**

| method | what it does |
|---|---|
| `int size()` | number of elements |
| `boolean add(E obj)` | puts `obj` at the end, returns `true` |
| `void add(int index, E obj)` | puts `obj` at `index`, later elements move to the right |
| `E get(int index)` | returns the element |
| `E set(int index, E obj)` | replaces the element, returns the old one |
| `E remove(int index)` | takes the element away and returns it, later elements move to the left |

**File and Scanner**

| member | what it does |
|---|---|
| `File(String pathname)` | the file with this name |
| `Scanner(File f)` | opens the file for reading |
| `int nextInt()`, `double nextDouble()`, `boolean nextBoolean()` | reads the next value |
| `String next()` | reads the next word |
| `String nextLine()` | reads to the end of the line |
| `boolean hasNext()` | whether something is left to read |
| `void close()` | closes the file |

**Object**

| method | what it does |
|---|---|
| `boolean equals(Object other)` | compares two objects |
| `String toString()` | text that describes the object |
