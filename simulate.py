import numpy as np
import matplotlib.pyplot as plt

def simulate_data(num_points=100, noise_level=0.1):
    """
    Simulates a dataset based on a linear model with added Gaussian noise.

    Parameters:
    num_points (int): Number of data points to simulate.
    noise_level (float): Standard deviation of the Gaussian noise.

    Returns:
    tuple: Arrays of x values and corresponding y values with noise.
    """
    x = np.linspace(0, 10, num_points)
    y = 2.5 * x + 1.0  # Linear model: y = 2.5x + 1.0
    noise = np.random.normal(0, noise_level, num_points)
    y_noisy = y + noise
    return x, y_noisy

if __name__ == "__main__":
    x, y_noisy = simulate_data()
    plt.scatter(x, y_noisy, label='Noisy Data')
    plt.plot(x, 2.5 * x + 1.0, color='red', label='True Model')
    plt.xlabel('X values')
    plt.ylabel('Y values')
    plt.title('Simulated Data with Noise')
    plt.legend()
    plt.show()
