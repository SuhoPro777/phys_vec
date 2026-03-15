from phys_vec import Vector, velocity, acceleration, displacement
from phys_vec import force, weight, gravity
from phys_vec import kinetic_energy, potential_energy
from phys_vec import momentum, impulse

# 1️⃣ Vektor yaratish
v1 = Vector(1, 2, 3)
v2 = Vector(4, 5, 6)

print("v1 =", v1)
print("v2 =", v2)

# 2️⃣ Operatorlar bilan ishlash
print("v1 + v2 =", v1 + v2)
print("v1 - v2 =", v1 - v2)
print("v1 * 2 =", v1 * 2)
print("v1 dot v2 =", v1.dot(v2))
print("v1 cross v2 =", v1.cross(v2))
print("v1 magnitude =", v1.mag())
print("Distance v1-v2 =", v1.distance(v2))

# 3️⃣ Physics modullaridan foydalanish
a = acceleration(v2, v1, 2)         # a = (v2 - v1)/t
v = velocity(v1, a, 3)              # v = v1 + a*t
s = displacement(v1, 3, a)          # s = v0*t + 0.5*a*t^2

print("\nAcceleration:", a)
print("Velocity:", v)
print("Displacement:", s)

# 4️⃣ Force moduli
F = force(10, a)                     # F = m*a
W = weight(5)                        # W = m*g
G = gravity(1000, 2000, 10)          # F = G*m1*m2/r^2

print("\nForce:", F)
print("Weight:", W)
print("Gravity force:", G)

# 5️⃣ Energy moduli
KE = kinetic_energy(5, v1)           # Kinetik energiya
PE = potential_energy(5, 10)         # Potentsial energiya

print("\nKinetic Energy:", KE)
print("Potential Energy:", PE)

# 6️⃣ Momentum moduli
p = momentum(5, v1)
J = impulse(5, v1, 10, v2)

print("\nMomentum:", p)
print("Impulse:", J)
