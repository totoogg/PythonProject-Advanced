from abc import ABCMeta

class ShapeMeta(ABCMeta):
    shape = {}

    def __init__(cls, name, bases, attrs):
        super().__init__(name, bases, attrs)
        if name in cls.shape:
            raise ValueError(f"Shape {name} already exists")
        cls.shape[name] = cls