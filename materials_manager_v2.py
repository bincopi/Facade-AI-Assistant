#  第三天学习内容，材料管理V2.0
from dataclasses import dataclass, asdict
import json
from pathlib import Path


# 定义材料类
@dataclass
class Material:
    name: str
    system: str
    price_per_m2: float
    density: float
    thickness_mm: float


# 读取函数
# 写出绝对路径
base_dir = Path(__file__).resolve().parent
json_path = base_dir / "materials.json"


def load_materials():
    if json_path.exists():
        with open(json_path, "r", encoding="utf-8") as f:
            data_list = json.load(f)
            if not isinstance(data_list, list):
                raise ValueError("JSON文件不是数组格式。")
            materials = [Material(**data) for data in data_list]
            
        return materials
        
    raise FileNotFoundError("JSON文件不存在，请联系管理员建立材料档案。")


# 查找材料
def find_material(name, materials):

    if isinstance(name, str):

        for material in materials:
            if material.name == name:
                return material
            
        return None
    
    raise TypeError("请输入中文名称。")


# 添加材料
def add_material(materials, new_material):

    if not isinstance(new_material, dict):
        raise TypeError("输入格式有误。")
    
    for material in materials:
        if new_material["name"] == material.name:
            return False
        
    materials.append(Material(**new_material))

    return True


# 保存新增材料到文件
def save_materials(materials):
    new_data_list = [asdict(material) for material in materials]
    
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(new_data_list, f, ensure_ascii=False, indent=4)

    return True

    
    





# 读取文件错误捕获
try:
    materials = load_materials()
    # print(materials)

except FileNotFoundError as e:
    print(e)
    raise SystemExit(1)

except json.JSONDecodeError as e:
    print(f"材料文件格式错误：{e}")
    raise SystemExit(1)

except TypeError as e:
    print(e)
    raise SystemExit(1)

except ValueError as e:
    print(e)
    raise SystemExit(1)


# 查找材料错误捕获
try:
    found_material = find_material("none", materials)
    if found_material is None:
        print("未找到需要的材料")
    else:
        print(f"{found_material.name}的价格是：{found_material.price_per_m2}元/㎡")

except ValueError as e:
    print(e)

except TypeError as e:
    print(e)


# 添加材料错误捕获
try:
    result = add_material(materials, {"name": "硅酮耐候密封胶", "system": "辅材", "price_per_m2": 36, "density": "none", "thickness_mm": "none"})

    if result:
        try:
            save_materials(materials)
            print("添加成功")
        except PermissionError as e:
            print(e)
    else:
        print("材料名称重复，添加失败")

except TypeError as e:
    print(e)


