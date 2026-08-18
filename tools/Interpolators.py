import numpy as np


def fastInterp1(x_data, y_data, x):
    return float(np.interp(x, x_data, y_data))