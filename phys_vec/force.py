from phys_vec.vector import Vector

def force(m, a):
    """
    F = m * a
    m : mass (scalar)
    a : Vector
    """
    return a * m

def weight(m, g=9.81):
    """
    W = m * g
    """
    return m * g

def gravity(m1, m2, r):
    """
    F = G * m1 * m2 / r^2
    """
    G = 6.67430e-11 
    return G * m1 * m2 / (r ** 2)