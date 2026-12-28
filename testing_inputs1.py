from inputs_tracker import InputsTracker

def test_input_tracker():
    inputs = InputsTracker()

    inputs.history = ["hello", "test", "goodbye"]
    assert inputs.any == "test"
    assert inputs.all != "test"

    inputs.history = ["exit", "exit"]
    assert inputs.any == "exit"
    assert inputs.all == "exit"

    inputs.reset()
    assert inputs.history == []

try:
    test_input_tracker()
    print("TEST 1: PASSED")

except AssertionError as e:
    print(f"TEST 1: FAILED - {e}")