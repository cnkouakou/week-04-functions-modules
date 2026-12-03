# Week 4 — Functions and Modules

This week you stop writing one-off scripts and start building reusable pieces: functions in modules that other code can import. Everything below builds on programs you have already written.

## Exercise 1 — Refactor earlier programs into functions (new file: `helpers.py`)

Take your guessing game (Week 2) and your contact book (Week 3) and refactor them:

- Pull the repeated logic into functions with clear names, parameters and return values — no function should both ask for input *and* do the calculation if you can separate those jobs.
- Put the shared helper functions in a new file called `helpers.py` and `import` them from your programs.
- Keep interactive code (the menus, the game loop) under `if __name__ == "__main__":` so that importing a module has no side effects.

There is no starter file and no test for this one — the point is restructuring *your* code until it reads cleanly.

## Exercise 2 — Password generator (file: `utils.py`)

Complete `generate_password(length=12)` in `utils.py`. It builds a random password from letters, digits and punctuation using the `random` and `string` modules.

## Exercise 3 — Date utilities (file: `utils.py`)

Complete both functions in `utils.py`. Both take `datetime.date` objects:

- `age_on(birth_date, on_date)` → the age in full years on that date. Raises `ValueError` if `on_date` is before `birth_date`.
- `days_until(target, today)` → the signed number of days from `today` to `target` (negative when `target` has already passed).

## Exercise 4 — The deliverable: a small package of helpers

Your Week 4 deliverable is a small package of reusable helpers: `utils.py` and `helpers.py` side by side, written so that another program could import and use them. Check that `import utils` and `import helpers` both work from this week's folder with nothing printed and nothing run.

## Run the self-check tests

From this week's folder:

```
python -m pytest
```

All tests should pass when Exercises 2 and 3 are complete.

## Submit

Push your work to your copy of this week's repository before the next session.
