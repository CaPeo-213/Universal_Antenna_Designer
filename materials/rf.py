from dataclasses import replace
from materials.material_database import MaterialDatabase
from materials.metals import METALS


def dielectric(name):
    row=MaterialDatabase().get_material(name)
    if row['type']!='dielectric':
        raise ValueError('Chọn vật liệu điện môi.')
    return row['epsilon_r'],row['tan_delta']


def apply(e,substrate='',metal=''):
    origin=getattr(e,'rf_origin',e)
    e=replace(origin)
    if substrate and any(p.dielectric for p in e.parts):
        er,loss=dielectric(substrate)
        e.data=dict(e.data,epsilon_r=er,tan_delta=loss)
    if metal:
        if metal not in METALS:
            raise ValueError("Không tìm thấy kim loại trong thư viện.")
        e.metal=metal
    e.rf_origin=origin
    e.rf_choice=dict(substrate=substrate,metal=metal)
    return e
