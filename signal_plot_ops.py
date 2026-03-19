import matplotlib.pyplot as plt

def load_signal_from_txt(path):
    values = []
    with open(path, "r") as file:
        for line in file:
            values.append(float(line.strip()))
    return values

def plot_signal(values):
    plt.plot(values)
    plt.show()

if __name__ == "__main__":
    data = load_signal_from_txt("ekg_signal.txt")
    plot_signal(data)
