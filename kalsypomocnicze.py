from element import Element

class Head(Element):
    def __init__(self, typ):
        super().__init__("head")
        
class Weapon(Element):
    def __init__(self, typ):
        super().__init__("weapon")

class Body(Element):
    def __init__(self, typ):
        super().__init__("body")

class Eye(Element):
    def __init__(self, typ):
        super().__init__("eye")
        
