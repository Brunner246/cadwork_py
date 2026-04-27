from dataclasses import dataclass

@dataclass(frozen=True)
class Point3D:
    x: float
    y: float
    z: float

    def __str__(self):
        return f"Point3D(x={self.x}, y={self.y}, z={self.z})"
    

    def __add__(self, other):
        if not isinstance(other, Point3D):
            return NotImplemented
        return Point3D(self.x + other.x, self.y + other.y, self.z + other.z)