Meatball
========

A project repository and personal SDK written in Python.


Getting Started
---------------

To get started, you need to just clone it, and read my code.

### Installation

```sh
git clone https://github.com/iods/python-meatball
```

Depending on your OS:

```sh
make {linux, osx}
```

Activate the virtual environment with `source venv/bin/activate` or paste it from the clipboard.

> Minimum Python version required is 3.6


Fortune cookie analysis
-----------------------

From the repository root, run `python -m dark.fortune.analyze` to summarize
[the collection](data/fortune.json) by color, restaurant and condition.
The report keeps unknown restaurants visible and counts each lucky number
at most once per slip. Slips without numbers still count toward the total.


Development
-----------

WIP.


Copyright
---------

Copyright (c) 2021, Rye Miller