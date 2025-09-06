import matplotlib.pyplot as plt

def show_signal_chart(prices, signal):
    plt.plot(prices, label="Ceny")
    plt.title(f"Sygnał: {signal}")
    plt.xlabel("Czas")
    plt.ylabel("Cena")
    plt.legend()
    plt.grid(True)
    plt.show()