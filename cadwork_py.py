import cadwork
import element_controller as ec
import utility_controller as uc
import attribute_controller as ac
import material_controller as mc
import bim_controller as bc
import utility_controller as uc


from collections import defaultdict
import sys
from pathlib import Path
from pprint import pprint

project_dir = Path(__file__).parent
venv_dir = project_dir / ".venv" / "Lib" / "site-packages"

sys.path.insert(0, str(project_dir))
sys.path.insert(0, str(venv_dir))


from point import Point3D
from materials import Material


if __name__ == "__main__":

    element_ids = ec.get_all_identifiable_element_ids()

    material_id_element_ids_map: dict[Material, list[int]] = defaultdict(list)
    for element_id in element_ids:
        material_name = ac.get_element_material_name(element_id)
        material_id = mc.get_material_id(material_name)
        material = Material(name=material_name, material_id=material_id)
        material_id_element_ids_map[material].append(element_id)

    print("Materials and their associated element IDs:")
    # pprint(material_id_element_ids_map)
    for material, ids in material_id_element_ids_map.items():
        print(f"{material}: {ids}")

    build_nr: int = uc.get_3d_build()
    print(f"Build number: {build_nr}")

    p1 = Point3D(1.0, 2.0, 3.0)
    print(p1)
    p2 = Point3D(4.0, 5.0, 6.0)

    p3 = p1 + p2
    print(p3)


    ac.set_user_attribute_name(6, "Test Attribute")

