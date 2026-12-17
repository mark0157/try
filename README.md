# try

Draw a pyramid of stars in the terminal. This small Python project keeps the
drawing code separate from the command line so you can change either one and
test the result.

## Quick start

With Python 3.11 or newer, run these commands from the repository root.
No third-party packages are needed.

```sh
python -m try_star 3
```

```text
  *
 ***
*****
```

The number sets the height in rows. Leave it out for five rows, or choose
an integer from 1 to 100. Run `python -m try_star --help` for usage.
On Windows, you can use `py` in place of `python`.

## Make a change

Edit [the drawing function](try_star/pyramid.py) to change the pattern.
[The command line](try_star/__main__.py) handles arguments and messages.
Add examples to [the tests](tests/) and run the whole suite from the root.

```sh
python -m unittest -v
```

## Optional installation

To use the `try-star` command from other folders, activate a virtual
environment and install the project in editable mode. Changes to the Python
files will take effect the next time you run it.

```sh
python -m pip install -e .
try-star 3
```
