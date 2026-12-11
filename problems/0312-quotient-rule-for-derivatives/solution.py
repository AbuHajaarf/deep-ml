import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    numerator = 0
    for num in range(len(g_coeffs)):
        numerator += g_coeffs[num] * (x ** (len(g_coeffs) - 1 - num))

    numerator_derivative = 0
    for num in range(len(g_coeffs) - 1):
        numerator_derivative += g_coeffs[num] * (len(g_coeffs) - 1 - num) * (x ** (len(g_coeffs) - 2 - num))

    denominator = 0
    for num in range(len(h_coeffs)):
        denominator += h_coeffs[num] * (x ** (len(h_coeffs) - 1 - num))

    denominator_derivative = 0
    for num in range(len(h_coeffs) - 1):
        denominator_derivative += h_coeffs[num] * (len(h_coeffs) - 1 - num) * (x ** (len(h_coeffs) - 2 - num))

    return (((denominator * numerator_derivative) - (numerator * denominator_derivative)) / (denominator ** 2))





    