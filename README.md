
# smartInputs

`smartInputs` is a small, dependency-free Python utility for checking multiple
console inputs without writing long chains of comparisons.

## Quick start

Copy one of the modules below into your project, or keep it beside your Python
script. No package installation is required.

```python
from inputs_strip import InputsTracker

inputs = InputsTracker()

first = inputs.ask("First answer: ")
second = inputs.ask("Second answer: ")

if inputs.any == "exit":
    print("At least one answer was exit.")
elif inputs.all == "yes":
    print("Both answers were yes.")
else:
    print(f"You entered {first!r} and {second!r}.")

inputs.reset()
```

`ask(prompt)` displays a prompt, reads one line, saves the answer in the
tracker's history, and returns it. The history remains available until you call
`reset()`.

## Matching inputs

- `inputs.any == "text"` is true when **at least one** saved answer matches.
- `inputs.all == "text"` is true when **every** saved answer matches.
- Both are false when the history is empty.
- You can also check several alternatives with membership syntax:
  `inputs.any in ["exit", "quit"]`.

Each answer is compared as text. The selected module determines whether
matching is case-sensitive and whether surrounding whitespace is ignored.

## Choose a matching behavior

| Module | Case-sensitive | Ignores surrounding whitespace |
| --- | --- | --- |
| `inputs_tracker.py` | Yes | No |
| `inputs_lower.py` | No | No |
| `inputs_strip.py` | Yes | Yes |
| `lower_strip.py` | No | Yes |

For example, with `inputs_lower.py`, `"YES"` matches `"yes"`. With
`inputs_strip.py`, `" yes "` matches `"yes"`.

Import `InputsTracker` from the module you choose; the API is the same for all
four variants:

```python
from inputs_tracker import InputsTracker
```

## Run the checks

The repository includes standalone assertion-check scripts. Run them from the
project directory:

```bash
python3 testing_inputs1.py
python3 testing_inputs2.py
python3 testing_inputs3.py
python3 testing_inputs4.py
```

Each script prints a `PASSED` message if its assertions succeed.

### Scope & Limitations

* **Strings (`str`) only:** Because `InputsTracker` wraps Python's built-in `input()`, all tracked values and comparisons must be strings (e.g., compare against `"5"`, not `5`). Numeric types like `int` or `float` are intentionally not supported.

### Grab Only What You Need

No packages, no config flags, and no unused code. Download just the single standalone file that matches your needs:

| File | Behavior | Quick Fetch (`curl`) |
| :--- | :--- | :--- |
| **`lower_strip.py`** | Ignores case and whitespace | `curl -O https://raw.githubusercontent.com/pydev10/smartInputs/main/lower_strip.py` |
| **`inputs_lower.py`** | Ignores case only | `curl -O https://raw.githubusercontent.com/pydev10/smartInputs/main/inputs_lower.py` |
| **`inputs_strip.py`** | Ignores leading/trailing spaces only | `curl -O https://raw.githubusercontent.com/pydev10/smartInputs/main/inputs_strip.py` |
| **`inputs_tracker.py`** | Exact string match (no normalization) | `curl -O https://raw.githubusercontent.com/pydev10/smartInputs/main/inputs_tracker.py` |

## License

Copyright (c) 2026 pydev10.

This project is licensed under the GNU Affero General Public License,
version 3 or (at your option) any later version (`AGPL-3.0-or-later`).
See [LICENSE](LICENSE) for the full text. Applicable copyright law, including
the Intellectual Property Code of the Philippines (Republic Act No. 8293), may
also apply.
