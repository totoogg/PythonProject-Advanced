from shapes import Shape, Rectangle, ShapeMeta, Circle

def show_shape_details(shape: Shape) -> None:
    print("Got shape",shape)
    print("Its area is", shape.area)
    print("Its perimeter is", shape.perimeter)

def show_all_shapes() -> None:
    for name, cls in ShapeMeta.shape.items():
        print("Shape", repr(name), "is", cls)
    print()
    for name, cls in Circle.shape.items():
        print("Shape", repr(name), "is", cls)

def main():
    show_all_shapes()
    print()

    circle_a = Circle(2)
    circle_b = Circle(3)

    rectangle_a = Rectangle(4, 5)
    rectangle_b = Rectangle(7, 7)

    print()

    print("also circle_a is circumference is", circle_a.circumference)
    print("also circle_b is circumference is", circle_b.circumference)

    try :
        circle_b.radius = 0
    except ValueError as e:
        print("could not update circle_b.radius, got error", e)

    try:
        rectangle_b.width = -1
    except ValueError as e:
        print("could not update rectangle_b.width, got error", e)

if __name__ == "__main__":
    main()