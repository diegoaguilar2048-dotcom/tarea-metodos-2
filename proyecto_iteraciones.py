import math

# Permitir uso de funciones matemáticas en eval
def f(x, func_str):
    return eval(func_str, {"x": x, "math": math, 
                           "sin": math.sin, "cos": math.cos, "tan": math.tan,
                           "exp": math.exp, "log": math.log, "sqrt": math.sqrt})

# Derivada numérica (para Newton-Raphson)
def df(x, func_str, h=1e-6):
    return (f(x + h, func_str) - f(x - h, func_str)) / (2*h)

# Método de Bisección
def biseccion(func_str, a, b, tol, max_iter=1000):
    if f(a, func_str) * f(b, func_str) >= 0:
        print("El intervalo no es válido.")
        return
    
    iteraciones = 0
    c = a
    error = abs(b - a)

    while error > tol and iteraciones < max_iter:
        c = (a + b) / 2
        if f(c, func_str) == 0:
            break
        elif f(a, func_str) * f(c, func_str) < 0:
            b = c
        else:
            a = c
        
        error = abs(b - a)
        iteraciones += 1

    print("\n--- Método de Bisección ---")
    print("Raíz aproximada:", c)
    print("Iteraciones:", iteraciones)
    print("Error:", error)

# Método de Newton-Raphson
def newton(func_str, x0, tol, max_iter=1000):
    iteraciones = 0
    error = float('inf')

    while error > tol and iteraciones < max_iter:
        dfx = df(x0, func_str)
        if dfx == 0:
            print("Derivada cero. No se puede continuar.")
            return
        
        x1 = x0 - f(x0, func_str) / dfx
        error = abs(x1 - x0)
        x0 = x1
        iteraciones += 1

    print("\n--- Método de Newton-Raphson ---")
    print("Raíz aproximada:", x0)
    print("Iteraciones:", iteraciones)
    print("Error:", error)

# Método de la Secante
def secante(func_str, x0, x1, tol, max_iter=1000):
    iteraciones = 0
    error = float('inf')

    while error > tol and iteraciones < max_iter:
        f_x0 = f(x0, func_str)
        f_x1 = f(x1, func_str)

        if f_x1 - f_x0 == 0:
            print("División por cero. No se puede continuar.")
            return
        
        x2 = x1 - f_x1 * (x1 - x0) / (f_x1 - f_x0)
        error = abs(x2 - x1)

        x0 = x1
        x1 = x2
        iteraciones += 1

    print("\n--- Método de la Secante ---")
    print("Raíz aproximada:", x1)
    print("Iteraciones:", iteraciones)
    print("Error:", error)