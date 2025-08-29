import math
class Area:
    def __init__(self):
        self.PI = math.pi

    def circle_area(self, radius):
        area = self.PI * radius * radius
        return area


def main():
    radius = float(input("Enter the radius of the circle: "))
    area = Area()
    circle_area = area.circle_area(radius)
    print("The area of the circle is:", circle_area)
if __name__ == "__main__":
    main()