# CS3713T – Programming Language Evaluation: Python

Code for my CS3713T Programming Languages project (Umm Al-Qura University), which evaluates Python using Sebesta's criteria.

**Author:** Basel Alotaibi

## Contents

| Path | Description |
|---|---|
| `examples/ex1_scope.py` | Dynamic typing, LEGB scoping, closures |
| `examples/ex2_objects.py` | Call by sharing, aliasing, mutable default arguments |
| `examples/ex3_errors.py` | Exceptions, run-time type errors, unenforced type hints |
| `examples/ex4_writability.py` | One task written three ways; lazy generators |
| `examples/ex5_threads.py` | The GIL: sequential vs threads vs processes |
| `wordfreq/wordfreq.py` | Case study: word-frequency command-line tool |
| `wordfreq/test_wordfreq.py` | Unit tests for the case study |
| `run_all.bat` | Runs everything on Windows in one click |

## Environment

- Windows 11 (build 10.0.26200.9974)
- CPython 3.11.0, pip 22.3
- mypy 2.5.0, Ruff 0.17.8
- Visual Studio Code 1.150.0 + Python extension

## How to run

Generate the test data (fixed seed, so it is the same on every machine):

```
python -c "import random; random.seed(42); words=[''.join(random.choice('abcdefghij') for _ in range(random.randint(2,7))) for _ in range(5000)]; open('sample.txt','w').write(' '.join(random.choice(words) for _ in range(2_000_000)))"
```

Run the examples:

```
python examples\ex1_scope.py
python examples\ex2_objects.py
python examples\ex3_errors.py
python examples\ex4_writability.py
python examples\ex5_threads.py
```

Run the case study and its tests:

```
cd wordfreq
python wordfreq.py ..\sample.txt 5
python -m unittest -v
mypy --strict wordfreq.py test_wordfreq.py
ruff check .
```

Or double-click `run_all.bat` to run everything.
