import numpy as np

def calculate(lst):
    """
    Recibe una lista de 9 números y devuelve un diccionario con mean, variance,
    standard deviation, max, min y sum calculados por columnas (axis=0),
    por filas (axis=1) y para la matriz aplanada.
    """
    if len(lst) != 9:
        raise ValueError("La lista debe contener nueve números")

    matriz = np.array(lst).reshape(3, 3)

    calculations = {
        'mean': [matriz.mean(axis=0).tolist(),
                 matriz.mean(axis=1).tolist(),
                 float(matriz.mean())],
        'variance': [matriz.var(axis=0).tolist(),
                     matriz.var(axis=1).tolist(),
                     float(matriz.var())],
        'standard deviation': [matriz.std(axis=0).tolist(),
                               matriz.std(axis=1).tolist(),
                               float(matriz.std())],
        'max': [matriz.max(axis=0).tolist(),
                matriz.max(axis=1).tolist(),
                int(matriz.max())],
        'min': [matriz.min(axis=0).tolist(),
                matriz.min(axis=1).tolist(),
                int(matriz.min())],
        'sum': [matriz.sum(axis=0).tolist(),
                matriz.sum(axis=1).tolist(),
                int(matriz.sum())]
    }

    return calculations
