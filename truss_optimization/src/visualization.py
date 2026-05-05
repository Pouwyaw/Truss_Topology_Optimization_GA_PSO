import matplotlib.pyplot as plt

def plot_history(history):
    plt.plot(history)
    plt.title("Convergence")
    plt.grid()
    plt.show()


def print_results(weight, displacement, stresses):
    print(f"Weight: {weight:.2f} kg")
    print(f"Max displacement: {displacement*1e3:.2f} mm")
    print(f"Max stress: {max(stresses):.2e}")