#parham peyravi tamrin 4
import numpy as np
import matplotlib.pyplot as plt
def plot_normal_dist(n, mean=0, std=1):
    data = np.random.normal(mean, std , n)
    plt.hist(data, bins=100, color='mediumblue', edgecolor='black', alpha=0.7)
    plt.grid(alpha=0.4, linestyle='--' , linewidth=0.6, color='gray')
    plt.title(f'Normal Distribution (n={n}, mean={mean}, std={std})')
    plt.xlabel('Value')
    plt.ylabel('Frequency')
    plt.show()
    return data
plot_normal_dist(10)
plot_normal_dist(1000)
plot_normal_dist(100000)