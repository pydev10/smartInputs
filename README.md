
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

## Using the modules in your project

Copy the module you choose into the same folder as the Python script that imports
it. For example, if `inputs_lower.py` is used by `app.py`, keep both files in
the same project directory:

```text
my-project/
├── app.py
└── inputs_lower.py
```

Then run the script from that directory:

```bash
python3 app.py
```

Python can find the module in this setup because it searches the directory
containing the running script. If you place the module elsewhere, add that
module's directory to `PYTHONPATH` or package/import it from a location visible
to Python. The standalone module must remain available at runtime.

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
project root with Python's module mode:

```bash
python3 -m Tests.testing_inputs1
python3 -m Tests.testing_inputs2
python3 -m Tests.testing_inputs3
python3 -m Tests.testing_inputs4
```

Each script prints a `PASSED` message if its assertions succeed.

## Run the demos

The repository also includes interactive demo scripts. Run them from the project
root with Python's module mode so they can import the matching module:

```bash
python3 -m Demos.inputs_demo1
python3 -m Demos.inputs_demo2
python3 -m Demos.inputs_demo3
python3 -m Demos.inputs_demo4
```

Additional demos without the `inputs_` prefix are available in `Demos/` and
follow the same pattern.

### Scope & Limitations

* **Strings (`str`) only:** Because `InputsTracker` wraps Python's built-in `input()`, all tracked values and comparisons must be strings (e.g., compare against `"5"`, not `5`). Numeric types like `int` or `float` are intentionally not supported.

### Grab Only What You Need

No packages, no config flags, and no unused code. Download just the single standalone file that matches your needs:

| File | Behavior | Quick Fetch (`curl`) |
| :--- | :--- | :--- |
| **`lower_strip.py`** | Ignores case and whitespace | `curl -fO https://raw.githubusercontent.com/pydev10/smartInputs/main/lower_strip.py` |
| **`inputs_lower.py`** | Ignores case only | `curl -fO https://raw.githubusercontent.com/pydev10/smartInputs/main/inputs_lower.py` |
| **`inputs_strip.py`** | Ignores leading/trailing spaces only | `curl -fO https://raw.githubusercontent.com/pydev10/smartInputs/main/inputs_strip.py` |
| **`inputs_tracker.py`** | Exact string match (no normalization) | `curl -fO https://raw.githubusercontent.com/pydev10/smartInputs/main/inputs_tracker.py` |

## License

Copyright (c) 2026 pydev10.

This project is licensed under **`LicenseRef-PolyForm-Internal-Use-1.0.0`**.
See [LICENSE.md](LICENSE.md) for the full text. Applicable copyright law, including
the Intellectual Property Code of the Philippines (Republic Act No. 8293), may
also apply.
