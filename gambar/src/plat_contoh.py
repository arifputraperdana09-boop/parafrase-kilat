import build123d as bd
from cad import model


@model
def plat_contoh():
    with bd.BuildSketch() as cut:
        bd.Rectangle(100, 60)
        with bd.Locations((-35, -15), (35, -15), (-35, 15), (35, 15)):
            bd.Circle(4, mode=bd.Mode.SUBTRACT)
        bd.Circle(10, mode=bd.Mode.SUBTRACT)
    return cut.sketch


if __name__ == "__main__":
    plat_contoh()
