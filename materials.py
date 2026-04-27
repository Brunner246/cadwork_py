from dataclasses import dataclass

@dataclass(frozen=True)
class Material:
    name: str
    material_id: int

    def __hash__(self) -> int:
        return hash(self.material_id)
    
    def __eq__(self, value: object) -> bool:
        if not isinstance(value, Material):
            return NotImplemented
        return self.material_id == value.material_id