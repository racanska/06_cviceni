import matplotlib.pyplot as plt

def draw_data(circle_1, circle_2):
    fig, ax = plt.subplots()

    c1 = plt.Circle((circle_1["x"], circle_1["y"]), circle_1["r"],
                    fill=False, color="blue", label="Circle 1")
    c2 = plt.Circle((circle_2["x"], circle_2["y"]), circle_2["r"],
                    fill=False, color="red", label="Circle 2")

    ax.add_patch(c1)
    ax.add_patch(c2)

    ax.set_aspect("equal")
    ax.set_xlim(min(circle_1["x"] - circle_1["r"], circle_2["x"] - circle_2["r"]) - 1,
                max(circle_1["x"] + circle_1["r"], circle_2["x"] + circle_2["r"]) + 1)
    ax.set_ylim(min(circle_1["y"] - circle_1["r"], circle_2["y"] - circle_2["r"]) - 1,
                max(circle_1["y"] + circle_1["r"], circle_2["y"] + circle_2["r"]) + 1)

    plt.grid()
    plt.title("Kružnice")
    plt.show()

c1 = {"x": 0, "y": 0, "r": 2}
c2 = {"x": 3, "y": 0, "r": 1}
draw_data(c1, c2)




