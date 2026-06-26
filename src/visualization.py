
import matplotlib.pyplot as plt

def plot_signal(y_true, y_pred):
    plt.figure()
    plt.plot(y_true.values[:200], label="true")
    plt.plot(y_pred[:200], label="pred")
    plt.legend()
    plt.title("Risk Signal")
    plt.show()
