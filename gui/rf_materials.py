from PySide6.QtWidgets import QComboBox
from materials.rf import MaterialDatabase,METALS,dielectric


def select(form,title,metal=False,default='',empty="Theo thiết kế"):
    w=QComboBox()
    w.rf_catalog=(metal,empty)
    w.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
    w.setMinimumContentsLength(13)
    if empty:
        w.addItem(empty,'')
    for name in (list(METALS) if metal else [r['name'] for r in MaterialDatabase().list_materials('dielectric')]):
        w.addItem(name,name)
    choose(w,default)
    form.addRow(title,w)
    return w


def choose(w,name):
    index=w.findData(name)
    if index<0:
        raise ValueError(f"Thiếu vật liệu {name}. Kiểm tra Quản lý vật liệu.")
    w.setCurrentIndex(index)


class PCB:
    def __init__(self,form,fields,change,default='Copper',extra=None):
        self.er,self.loss=fields['er'],fields['loss']
        self.change=change
        self.sub=select(form,"Điện môi",empty="Tùy chỉnh")
        self.metal=select(form,"Kim loại",True,default,None)
        self.sub.currentIndexChanged.connect(self.fill)
        self.metal.currentIndexChanged.connect(change)
        self.extra={}
        for key,(title,value) in (extra or {}).items():
            w=select(form,title,True,value,None)
            w.currentIndexChanged.connect(change)
            self.extra[key]=w
        for w in (self.er,self.loss):
            w.valueChanged.connect(self.sync)
        self.sync()

    def fill(self,*_):
        name=self.sub.currentData()
        if name:
            for w,value in zip((self.er,self.loss),dielectric(name)):
                prev=w.blockSignals(True)
                w.setValue(value)
                w.blockSignals(prev)
        self.change()

    def sync(self,*_):
        prev=self.sub.blockSignals(True)
        index=0
        for i in range(1,self.sub.count()):
            if dielectric(self.sub.itemData(i))==(self.er.value(),self.loss.value()):
                index=i
                break
        self.sub.setCurrentIndex(index)
        self.sub.blockSignals(prev)

    def restore(self,p):
        choose(self.metal,p.metal)
        for k,w in self.extra.items():
            choose(w,getattr(p,k))
        self.sync()

    def values(self):
        return dict(metal=self.metal.currentData(),**{k:w.currentData() for k,w in self.extra.items()})


def update_lists(panel):
    # Preserve numerical fields and selections while refreshing available materials.
    for box in panel.findChildren(QComboBox):
        if not hasattr(box,'rf_catalog'):
            continue
        metal,empty=box.rf_catalog
        names=list(METALS) if metal else [r['name'] for r in MaterialDatabase().list_materials('dielectric')]
        selected=box.currentData()
        old=box.blockSignals(True)
        try:
            box.clear()
            if empty:
                box.addItem(empty,'')
            for name in names:
                box.addItem(name,name)
            if selected and selected not in names and metal:
                box.addItem(selected+' (đã xóa)',selected)
            box.setCurrentIndex(max(0,box.findData(selected)))
        finally:
            box.blockSignals(old)
        if metal and selected and selected not in names:
            box.currentIndexChanged.emit(box.currentIndex())
