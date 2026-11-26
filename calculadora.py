def calcular(a, b, operacion):
    if operacion == 'suma':
        return a + b
    if operacion == 'resta':
        return a - b
    if operacion == 'multiplicacion':
        return a * b
    if operacion == 'division':
        if b == 0:
            raise ValueError('No se puede dividir para cero.')
        return a / b
    raise ValueError('Operación no válida.')
