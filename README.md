# Python Learning Notebooks and Scripts

Learn Python with 19 Jupyter notebooks and a set of short scripts. The [notebooks](#notebook-guide) cover basic syntax through object-oriented programming and include a two-player tic-tac-toe game. The [scripts](#running-the-scripts) show how to import functions, check whether a file is running directly, and [test a function with `unittest`](#unit-testing).

## Notebook Guide

Start with the introduction, then explore the topics below. All notebooks are in [`notebooks/`](notebooks/).

| Notebook | What it covers |
| --- | --- |
| [First steps](notebooks/python-start.ipynb) | Basic calculations, indentation, types, and Python syntax. |
| [Strings](notebooks/python-strings.ipynb) | Indexing, slicing, immutability, string methods, and formatting with `format()` and f-strings. |
| [Lists](notebooks/python-lists.ipynb) | Creating and modifying lists, slicing, sorting, enumeration, comprehensions, nested lists, and shallow copying. |
| [Tuples](notebooks/python-tuples.ipynb) | Immutable sequences, slicing, concatenation, repetition, tuple methods, starred unpacking, and nesting. |
| [Sets](notebooks/python-sets.ipynb) | Creating sets, adding items, uniqueness, and removing duplicate characters. |
| [Dictionaries](notebooks/python-dictionaries.ipynb) | Creating, reading, updating, and deleting entries; dictionary views, copying, iteration, nesting, comprehensions, frequency counting, and merging. |
| [Booleans](notebooks/python-booleans.ipynb) | Introductory examples of `True`, `False`, equality comparisons, and `or`. |
| [Operators and iteration tools](notebooks/python-operators.ipynb) | Comparisons, logical and membership operators, equality versus identity, floating-point comparisons, `range()`, `enumerate()`, `zip()`, `min()`, `max()`, random values, and user input; includes practice exercises, hints, and solutions. |
| [Conditional statements](notebooks/python-statements.ipynb) | `if`, `elif`, and `else`; indentation, truthiness, branch order, and case-sensitive string comparisons, with practice prompts. |
| [Loops](notebooks/python-loop.ipynb) | `for` and `while` loops, running totals, tuple unpacking, dictionary iteration, loop `else`, and control with `pass`, `continue`, and `break`. |
| [Functions](notebooks/python-functions.ipynb) | Definitions, defaults, printing versus returning, argument types and `+`, even-number checks and filtering, tuple unpacking, a guessing game, `*args`, `**kwargs`, alternating-case string exercises, `map()`, `filter()`, lambda expressions, nested functions, LEGB scope, `global`, twelve additional function exercises, a bonus letter-pattern exercise, and homework on sphere volume, inclusive ranges, letter-case counts, unique elements, multiplication, palindromes, and pangrams. |
| [Object-oriented programming](notebooks/python-oops.ipynb) | Classes, instances, initialization, class and instance attributes, methods, inheritance, overriding, polymorphism, duck typing, `NotImplementedError`, and special methods; includes `Line` and `Cylinder` assignments and bank account (`Account`) and library book (`LibraryBook`) challenges with worked solutions. |
| [File handling](notebooks/python-files.ipynb) | Reading, writing, appending, file positions, context managers, and file modes. |
| [Error handling](notebooks/python-error-handling.ipynb) | Tracebacks, file errors, and input validation with `try`, `except`, `else`, and `finally`. Includes three worked exercises on invalid values in a loop, division by zero, and squaring an integer entered by the user. |
| [Practice exercises](notebooks/python-fun.ipynb) | Loops with strings and a list-based to-do example. |
| [Tic-tac-toe](notebooks/python-tic-tac-toe.ipynb) | An interactive widget-based game with winner checks and a reset control. |
| [Tic-tac-toe v2: input exercises and two-player game](notebooks/python-tic-tac-toe-v2.ipynb) | Board display, input conversion and validation, list-editing practice, and a ten-step two-player game with random starting order, player and marker turn indicators, win and draw checks, and replay. |
| [Emoji rain](notebooks/python-emoji-rain.ipynb) | An animated widget demo using random values, timing, and a background thread. |
| [Simple example](notebooks/example.ipynb) | Printing a greeting and a fruit list. |

## Repository Layout

```text
notebooks/              Jupyter lessons, exercises, and demos
files/                  Sample text files for the file-handling notebook
scripts/
    hello_world.py      Print a greeting and a list of fruits
    pylint_example.py   Practice checking a script with Pylint
    imports/
        package_demo.py Call functions from modules and packages
        modules/        Standalone module
        packages/       Package with a nested subpackage
    main_guard/
        demo_module.py  Compare direct execution with importing
        import_demo.py  Import demo_module and call its function
    unit_testing/
        cap.py          Convert text to title case
        test_cap.py     Test single words and phrases with unittest
requirements.txt        Packages for the notebooks and extra practice
LICENSE                 MIT license
```

## Running the Scripts

Run the scripts from the repository root with Python 3. They need no third-party packages. Start with the greeting and the number-printing example.

```powershell
python scripts/hello_world.py
python scripts/pylint_example.py
```

If you have Pylint installed, run `python -m pylint scripts/pylint_example.py` to check the second script.

### Modules and Packages

```powershell
python scripts/imports/package_demo.py
```

[`package_demo.py`](scripts/imports/package_demo.py) imports `my_func` directly from [`modules/my_module.py`](scripts/imports/modules/my_module.py). It also imports two modules, [`script`](scripts/imports/packages/script.py) and [`subscript`](scripts/imports/packages/subpackages/subscript.py). Both define a function named `display`. The module names in `script.display()` and `subscript.display()` tell Python which function to call.

### Running a File vs. Importing It

Run [`demo_module.py`](scripts/main_guard/demo_module.py) first, then run [`import_demo.py`](scripts/main_guard/import_demo.py) and compare the output.

```powershell
python scripts/main_guard/demo_module.py
python scripts/main_guard/import_demo.py
```

When you run `demo_module.py` directly, Python sets its `__name__` to `"__main__"`. When `import_demo.py` imports it, Python sets the imported module's `__name__` to `"demo_module"`. The top-level `print()` in `demo_module.py` runs in both cases, but the `if __name__ == "__main__"` check selects a different message.

The output of `python scripts/main_guard/import_demo.py` shows that the import finishes before `import_demo.py` prints its own message and calls `demo_module.func()`.

```text
This is demo_module.py
demo_module.py is being imported
This is import_demo.py
Function in demo_module.py
import_demo.py is being run directly
```

### Unit Testing

The `cap_text()` function in [`cap.py`](scripts/unit_testing/cap.py) uses `str.title()` to convert text to title case. [`test_cap.py`](scripts/unit_testing/test_cap.py) uses Python’s built-in `unittest` module to check that `"hello"` becomes `"Hello"` and `"hello world"` becomes `"Hello World"`.

Run both tests from the repository root. The `-v` flag shows each test name and result.

```powershell
python -m unittest discover -s scripts/unit_testing -v
```

If both tests pass, the output ends with `OK`.

## Notebook Setup

Use Python 3 with pip. Run these commands from the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

JupyterLab provides the notebook interface. The tic-tac-toe and emoji-rain demos use IPython display functions and `ipywidgets`. [`requirements.txt`](requirements.txt) also includes NumPy, pandas, and Requests for extra practice.

## Running the Notebooks

With the virtual environment active, start JupyterLab from the repository root:

```powershell
jupyter lab
```

Open a notebook in `notebooks/` and select the Python kernel associated with `.venv`. Run cells from top to bottom because later examples often depend on variables created or modified earlier. Restart the kernel when you want to begin with a clean state.

You can also open the notebooks in VS Code with the Python and Jupyter extensions and select `.venv` as the notebook kernel.

### Notes for Specific Notebooks

- **Object-oriented programming:** Run each section's class definitions before its example calls. Later sections redefine `Sample`, `Dog`, `Cat`, and `Animal`; rerun the appropriate definitions and recreate instances when revisiting earlier examples. Methods that print messages implicitly return `None`, so wrapping their calls in `print()` displays an additional `None`. The `Circle` example stores its area during initialization but calculates circumference on each method call.
- **OOP special methods and errors:** `Sample` and `Book` demonstrate `__str__` and `__len__`. The base `Animal.speak()` raises `NotImplementedError` if called directly; the later subclasses override it. In the `Book` example, `del b` removes the name, so reading it or deleting it again raises `NameError`. The saved deletion error reflects a repeated call. The `__del__` message depends on object finalization, which may be delayed by other references or notebook history.
- **OOP assignments:** Section 12 adds `Line` methods for distance and slope between two coordinate tuples and `Cylinder` methods for volume and total surface area. Try the prompts before running the worked solutions. `Line.slope()` raises `ZeroDivisionError` for equal x-coordinates. `Cylinder` takes height before radius, defaults both to `1`, and uses `3.14` for pi.
- **Bank account challenge:** Section 13 defines `Account` with an owner and a balance that defaults to `0`. Run the class definition, then the examples in order: starting at `100`, depositing `50`, and withdrawing `75` leaves `75`. Withdrawing `500` prints `Insufficient funds` and preserves that balance. `print(acct1)` shows the owner and balance. Deposits and withdrawals print messages and return `None`; negative amounts and negative starting balances are not validated.
- **Library book challenge:** Section 14 defines `LibraryBook` with a title, author, and an `is_borrowed` flag that starts as `False`. Each instance represents one physical copy. Run the definition before the examples, then borrow and return the book; repeated borrowing or returning prints a message without changing its state. `print(book)` shows its title, author, and `Available` or `Borrowed` status. Both transaction methods print messages and return `None`.
- **File handling:** Relative paths such as `../files/temp.txt` assume the kernel's working directory is `notebooks/`. Check it with `%pwd` and, if it is the repository root, use `%cd notebooks` before running the examples. Some cells create, overwrite, or append to files in `files/`.
- **Error handling** — Run one cell at a time and enter `20` at the first prompt. Adding the string returned by `input()` to an integer raises `TypeError`. Continue to the next cell to see how `except` handles the error. In a fresh kernel, reading `result` raises `NameError` because the assignment failed. Run the file example from `notebooks/` so it opens [`testfile`](notebooks/testfile) in read mode before attempting to write.
- **Integer input** — Try `3.5` followed by `-4` in both `ask_for_int()` and `ask()`. Both functions prompt again after `3.5`. In Section 5, `ask_for_int()` prints its `finally` message even after accepting `-4`, then stops. In Section 6, `ask()` exits the loop and prints the square, `16`.
- **Expected errors:** The strings notebook demonstrates an invalid attempt to modify a string. The file-handling notebook demonstrates opening a missing file and exclusive creation of an existing file. The tuples notebook also demonstrates `index()` raising `ValueError` for a missing value. The functions notebook demonstrates `TypeError` when `+` is used with unsupported argument types, such as dictionaries or an integer and a string, and when too many arguments are passed to the fixed-parameter version of `my_func`. These cells intentionally raise errors; inspect the explanation and continue with the next cell. Run All may stop at an unhandled error.
- **Operators and iteration tools:** Predict the comparison results before running them, then change the completed practice conditions to explore boundaries. Expand the hints and solutions after attempting the exercises. Run the later examples in order to prepare the lists used by `enumerate()`, `zip()`, membership checks, and random shuffling. The final `input()` cell waits for a whole number such as `42`; blank or non-integer input raises `ValueError`.
- **Statements and loops:** Change inputs to explore different branches and iterations. The loops notebook reuses variables such as `my_list`; rerun the relevant setup cell before revisiting an example. When experimenting with `while`, keep an update or exit condition that lets the loop finish; interrupt the kernel if it runs indefinitely.
- **Functions:** Run the definitions before their calls. Later cells redefine `print_hello` to accept a default name and change `check_even_list` from returning a Boolean to returning a list of even numbers. Several versions of `my_func` demonstrate fixed parameters, `*args`, `**kwargs`, and the final filtering and string exercises; each definition replaces the previous one. Rerun the corresponding definition when revisiting an earlier example. Compare the value returned by `add_numbers` with the `None` returned by `print_item`. The guessing game waits for input: enter `0`, `1`, or `2` at the prompt.
- **Interactive demos:** Run the setup cell to display the widgets. Use the emoji-rain demo's stop control to end the animation and the tic-tac-toe reset control to start a new game.
- **Tic-tac-toe v2 board:** Run the cells in order to define `display` and create three separate row lists. A space represents an empty square; `row1[2] = 'X'` places an `X` in the top-right square because list indices start at zero. Rerun the row-initialization cell to clear the board. These introductory row lists are separate from the single-list board used in the later ten-step game. The game uses `IPython.display.clear_output()` to refresh the board in Jupyter; widgets are not required.
- **Tic-tac-toe v2 input:** Each `input()` call waits for a response and returns a string. Enter a whole number such as `4` for the `int()` conversion example; blank input, `hello`, or `3.5` raises `ValueError`. For the column-index example, enter `0`, `1`, or `2` to read the left, center, or right square of `row2`. This lookup does not place a mark. The direct conversion does not validate bounds: Python also accepts negative indices from `-3` through `-1`, while indices outside `-3` through `2` raise `IndexError` when used to access the row.
- **Tic-tac-toe v2 validation:** Define `user_choice` before calling it. The function retries until digit text passes a membership check against `range(0, 10)`, then returns an integer. It accepts `0` through `9`, despite the prompt saying `0-10`; this is a separate validation exercise, and its result is not restricted to the board's three column indices. Try `hello`, then `10`, then `2` to see the retry messages and a successful return. Signs, decimal points, and whitespace fail the digit check. Some Unicode digits pass `isdigit()` but cannot be converted by `int()`, so they can still raise `ValueError`.
- **Tic-tac-toe v2 interaction:** Run the definitions of `display_game`, `position_choice`, `replacement_choice`, and `gameon_choice` before their example calls. This exercise uses a separate three-item list, initialized to `[0, 1, 2]`. Choose exactly `0`, `1`, or `2`, enter a replacement string, then enter uppercase `Y` to repeat or `N` to stop. Replacements change the list in place and may overwrite any position; they are not restricted to `X` or `O`. For a single update, choose `1`, enter `X`, then enter `N` to see `[0, 'X', 2]` and exit. Rerunning the loop cell in this section resets the list.
- **Tic-tac-toe v2 game:** Run the function definitions in steps 1-9, then the game cell in step 10; the intermediate test calls are optional. The board has ten entries with index `0` unused. Positions run left to right across the top (`1-3`), middle (`4-6`), and bottom (`7-9`) rows. Player 1 chooses `X` or `O`, and either player may randomly go first. Step 10 uses a player-to-marker dictionary and one shared move loop. After refreshing the board, it shows the current player and marker, such as `Player 1's turn (X)`. A win is checked before a draw, and turns switch only while the round continues. Enter `Yes` at the replay prompt to reset the board, choose markers, and select a starter again.
- **Tic-tac-toe v2 game input limits:** Enter `X` or `O` for marker choice: the current `player_input()` returns inside its loop, so invalid markers are not retried. `player_choice()` retries out-of-range integers and occupied squares, but blank or non-integer input raises `ValueError`. The readiness prompt strips spaces and accepts responses starting with `y`, ignoring case; blank input skips the round. The replay prompt accepts only `yes`, ignoring case but retaining spaces; `Y` does not replay. These prompts have different rules from the earlier list-editing exercise.
- **Map, filter, and lambdas:** The map and filter section transforms numbers and strings with `map()`, keeps matching numbers with `filter()`, and uses short lambda expressions as callbacks. Both built-ins return iterators; the examples consume them with a loop or `list()`. Run the section in order: `my_nums` changes from five numbers to six, `check_even` is redefined, and a lambda replaces the named `square` function. The section ends by reversing each name's characters while preserving the order of the names.
- **Nested statements and scope:** Follow the LEGB lookup order: local, enclosing, global, then built-in. The examples demonstrate shadowing, case-sensitive names (`X` versus `x`), and updating a module-level variable with `global`. The explanations also distinguish reading an enclosing name from rebinding it with `nonlocal`. Run the cells in order because `greet`, `func`, and `x` are redefined; the later `func()` takes no arguments and changes the global `x` from `50` to `100` when called.
- **Function practice:** After the scope examples, the functions notebook includes twelve exercises and worked solutions, plus a bonus letter-pattern exercise, followed by Functions and Methods Homework. Topics include numeric conditions, string transformations, adjacent list values, summing selected values, ordered subsequences, and counting primes. Try each prompt before running its solution, then compare the sample calls with your own inputs. `animal_crackers` expects a two-word string and ignores letter case; `blackjack` expects three integers between `1` and `11`; `summer_69` assumes each `6` is followed by a `9`. Compare `count_primes` and `count_primes_v2` on the same integer inputs; both return `0` for values below `2`. The bonus `print_big` function supports lowercase letters `a` through `e` and prints a message for unsupported input.

### Function Practice Guide

These exercises are in [`python-functions.ipynb`](notebooks/python-functions.ipynb), after the scope examples.

| Function | Practice topic |
| --- | --- |
| `lesser_of_two_evens` | Return the smaller number when both are even, otherwise the larger. |
| `animal_crackers` | Compare the first letters of two words without case sensitivity. |
| `makes_twenty` | Check whether either number or their sum equals `20`. |
| `old_macdonald` | Capitalize the first and fourth letters of a name, with a message for names shorter than four characters. |
| `master_yoda` | Reverse word order using splitting, slicing, and joining. |
| `almost_there` | Use absolute differences to check whether a number is within `10` of `100` or `200`. |
| `has_33` | Scan a list for adjacent `3` values. |
| `paper_doll` | Repeat each character three times. |
| `blackjack` | Practice conditional scoring with a total of `21`, an adjustment for `11`, and a `BUST` result. |
| `summer_69` | Sum list values while skipping each section from `6` through the next `9`, inclusive. |
| `spy_game` | Check for `0`, `0`, and `7` in order, allowing other values between them. |
| `count_primes`, `count_primes_v2` | Count primes up to and including an integer using two approaches: division by previously found primes and trial division up to the candidate's square root. |
| `print_big` (bonus) | Print a five-row star pattern for a lowercase letter from `a` through `e`. |

### Functions and Methods Homework

The final section of [`python-functions.ipynb`](notebooks/python-functions.ipynb) adds these exercises:

| Function | Practice topic |
| --- | --- |
| `vol` | Return a sphere's volume from its radius using `(4/3) * pi * rad**3`. |
| `ran_check` | Print whether an integer belongs to the inclusive range from `low` to `high`. |
| `ran_check_bool` | Return the same inclusive integer-range check as a Boolean. |
| `up_low` | Print the original string and its uppercase and lowercase letter counts using `isupper()` and `islower()`. |
| `unique_list` | Return distinct hashable list elements using `list(set(lst))`; input order is not preserved. |
| `multiply` | Return the product of all numbers in a list, starting from `1`. |
| `palindrome` | Check whether a string reads the same backward after removing spaces and converting to lowercase. |
| `ispangram` | Check whether a string contains every letter of an alphabet, defaulting to the lowercase English alphabet. |

Use integer bounds with `low <= high` for the range exercises. Compare `ran_check`, which prints a message and returns `None`, with `ran_check_bool`, which returns `True` or `False`.

`up_low` ignores characters with neither uppercase nor lowercase status, such as digits, spaces, and punctuation. It scans the string once in O(n) time with O(1) extra space for the counters. The sample `Hello Mr. Rogers, how are you this fine Tuesday?` produces 4 uppercase and 33 lowercase letters.

`unique_list` requires hashable elements, such as numbers or strings. Its set conversion removes duplicates but does not guarantee the order of first occurrence, despite the sample call's comment. `multiply([1, 2, 3, -4])` returns `-24`; an empty list returns `1`.

`palindrome` ignores literal spaces and letter case, so `palindrome('Nurses run')` returns `True`; punctuation and other whitespace remain significant. `ispangram` lowercases the input and checks for every character in `alphabet`. The default recognizes `The quick brown fox jumps over the lazy dog` as a pangram. Run the cell containing `import string` and the function definition before the sample calls.

## Contributing

This repository is for personal learning. Corrections, clearer explanations, and additional exercises are welcome through issues or pull requests. Keep examples focused and include any setup instructions they require.

## License

Licensed under the [MIT License](LICENSE). Copyright (c) 2024-2026 Kanwal Preet Singh.
