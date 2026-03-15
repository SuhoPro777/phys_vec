import math

class Vector:
    """
    2D/3D Vector class with Python operators
    +, -, *, / work normally
    Methods:
        dot(), cross(), mag(), unit(), angle_with(), proj(), distance()
    """
    class Coordinates:
        """Nested class to manage x, y, z coordinates"""
        def init(self, x, y, z=0):
            self.x = x
            self.y = y
            self.z = z

    class Angle:
        """Nested class to compute angle between vectors"""
        def init(self, v1, v2):
            self.v1 = v1
            self.v2 = v2

        def compute(self):
            return math.acos(self.v1.dot(self.v2)/(self.v1.mag()*self.v2.mag()))

    def init(self, x, y, z=0):
        self.coord = self.Coordinates(x, y, z)

    def repr(self):
        return f"Vector({self.coord.x}, {self.coord.y}, {self.coord.z})"

    # Python operatorlar
    def add(self, other):
        return Vector(self.coord.x + other.coord.x,
                      self.coord.y + other.coord.y,
                      self.coord.z + other.coord.z)

    def sub(self, other):
        return Vector(self.coord.x - other.coord.x,
                      self.coord.y - other.coord.y,
                      self.coord.z - other.coord.z)

    def mul(self, scalar):
        return Vector(self.coord.x * scalar,
                      self.coord.y * scalar,
                      self.coord.z * scalar)

    def rmul(self, scalar):
        return self.mul(scalar)

    def truediv(self, scalar):
        return Vector(self.coord.x / scalar,
                      self.coord.y / scalar,
                      self.coord.z / scalar)

    # Vektor metodlari
    def dot(self, other):
        return (self.coord.x * other.coord.x +
                self.coord.y * other.coord.y +
                self.coord.z * other.coord.z)

    def cross(self, other):
        return Vector(
            self.coord.y*other.coord.z - self.coord.z*other.coord.y,
            self.coord.z*other.coord.x - self.coord.x*other.coord.z,
            self.coord.x*other.coord.y - self.coord.y*other.coord.x
        )

    import math

    def mag(self):
        return math.sqrt(self.coord.x2 + self.coord.y2 + self.coord.z**2)

    def unit(self):
        m = self.mag()
        if m == 0: return Vector(0,0,0)
        return self / m

    def angle_with(self, other):
        return math.acos(self.dot(other)/(self.mag()*other.mag()))

    @staticmethod
    def distance(v1, v2):
        dx = v1.coord.x - v2.coord.x
        dy = v1.coord.y - v2.coord.y
        dz = v1.coord.z - v2.coord.z
        return math.sqrt(dx**2 + dy**2 + dz**2)
    @classmethod
    def origin(cls):
        return cls(0,0,0)