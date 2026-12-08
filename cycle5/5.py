from graphics import rectangle, circle
from graphics.three_d_graphics import cuboid, sphere


l = 10
b = 5
print("Rectangle Area:", rectangle.area(l, b))
print("Rectangle Perimeter:", rectangle.perimeter(l, b))


r = 7
print("Circle Area:", circle.area(r))
print("Circle Perimeter:", circle.perimeter(r))


l = 5
b = 4
h = 3
print("Cuboid Surface Area:", cuboid.area(l, b, h))
print("Cuboid Perimeter:", cuboid.perimeter(l, b, h))


r = 7
print("Sphere Surface Area:", sphere.area(r))
print("Sphere Perimeter:", sphere.perimeter(r))

