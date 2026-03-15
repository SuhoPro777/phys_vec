from phys_vec import *

v1 = Vector(1,2,3)
v2 = Vector(4,5,6)

print("v1 + v2 =", v1 + v2)
print("v1 dot v2 =", v1.dot(v2))
print("v1 cross v2 =", v1.cross(v2))
print("v1 magnitude =", v1.mag())
print("v1 unit vector =", v1.unit())

a = acceleration(v2, v1, 2)
v = velocity(v1, a, 3)
s = displacement(v1, 3, a)

F = force(10, a)
KE = kinetic_energy(5, v1)

print("Acceleration:", a)
print("Velocity:", v)
print("Displacement:", s)
print("Force:", F)
print("Kinetic Energy:", KE)