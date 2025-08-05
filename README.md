# Lucas Sequence Generator

This Python script generates the **Lucas sequence** up to `n` terms.

---

## What Is the Lucas Sequence?

The **Lucas sequence** is similar to the Fibonacci sequence but starts with:
L(0) = 2
L(1) = 1

Then:
L(n) = L(n−1) + L(n−2)

**Example:**
2, 1, 3, 4, 7, 11, 18, ...

---

## How It Works

1. Initializes `a = 2` and `b = 1`.
2. Iteratively appends the next term by summing the previous two.
3. Continues for `n` terms.

---

## How to Run

Save the script as `lucas_sequence_generator.py` and run:

```bash
python lucas_sequence_generator.py

