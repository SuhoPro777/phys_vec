# phys_vec/energy.py
import math_lib as ml

def kinetic_energy(m, v):
    """
    KE = 0.5 * m * |v|^2
    v : Vector
    """
    return 0.5 * m * v.mag()**2

def potential_energy(m, h, g=9.81):
    """
    PE = m * g * h
    """
    return m * g * h