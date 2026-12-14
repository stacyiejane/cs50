import numpy as np

def softmax(x: np.ndarray) -> np.ndarray:
    exp_x = np.exp(x)
    return exp_x / np.sum(exp_x)

def test_softmax_sums_to_one() -> None:
    probs = softmax(np.array([2.0, 1.0, 0.1]))
    assert np.isclose(probs.sum(), 1.0)
    assert np.argmax(probs) == 0