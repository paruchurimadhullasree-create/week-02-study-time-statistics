"""Compare gradient descent rates from identical initial conditions."""
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

x = np.array([1.0, 2.0, 3.0])
y = np.array([2.0, 4.0, 6.0])
LEARNING_RATES = [0.01, 0.1, 0.3]
INITIAL_WEIGHT = 0.0
ITERATIONS = 30

def loss_and_gradient(w):
    residual = w * x - y
    loss = float(np.mean(residual ** 2))
    gradient = float(2 * np.mean(x * residual))
    return loss, gradient

def run(rate):
    w = INITIAL_WEIGHT
    losses = []
    weights = []
    for _ in range(ITERATIONS + 1):
        loss, gradient = loss_and_gradient(w)
        losses.append(loss)
        weights.append(w)
        w -= rate * gradient
    return np.array(weights), np.array(losses)

def main():
    Path("outputs").mkdir(exist_ok=True)
    histories = {}
    rows = ["Gradient descent comparison (same x, y, initial weight=0)"]
    for rate in LEARNING_RATES:
        weights, losses = run(rate)
        histories[rate] = losses
        rows.append(
            f"rate={rate}: initial_loss={losses[0]:.6f}, "
            f"final_recorded_loss={losses[-1]:.6f}, "
            f"final_recorded_weight={weights[-1]:.6f}, "
            f"loss_decreased={bool(losses[-1] < losses[0])}"
        )

    fig, ax = plt.subplots(figsize=(8, 5))
    for rate, losses in histories.items():
        ax.plot(range(len(losses)), losses, marker="o", markersize=2,
                label=f"learning rate {rate}")
    ax.set_xlabel("Iteration")
    ax.set_ylabel("Mean squared error (loss)")
    ax.set_title("Gradient Descent: Loss vs Iteration")
    ax.grid(True)
    ax.legend()
    fig.tight_layout()
    fig.savefig("outputs/loss_vs_iteration.png", dpi=160)
    plt.close(fig)

    result = "\\n".join(rows) + "\\n"
    print(result, end="")
    Path("outputs/gradient_descent_output.txt").write_text(result, encoding="utf-8")

if __name__ == "__main__":
    main()
