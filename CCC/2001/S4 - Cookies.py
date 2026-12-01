#Problem S4: Cookies - 2001 (SirNooby)
chips = int(input())
points = []
radius = 0.0

for i in range(chips):
    x, y = map(int, input().split())
    points.append((x, y))

for i in range(chips):
    x, y = points[i]

    for v in range(i + 1, chips):
        x2, y2 = points[v]
        a = (((x2 - x)**2) + ((y2 - y)**2))**0.5

        radius = max(radius, a)

        for k in range(v + 1, chips):
            x3, y3 = points[k]
            b = (((x3 - x)**2) + ((y3 - y)**2))**0.5
            c = (((x3 - x2)**2) + ((y3 - y2)**2))**0.5

            sides = sorted([a, b, c])

            if sides[0]**2 + sides[1]**2 > sides[2]**2:
                area = abs(x * (y2 - y3) + x2 * (y3 - y) + x3 * (y - y2)) / 2
                radius = max(radius, (a * b * c) / (2 * area))

print(round(radius, 2))

#Once all sides are computed, if acute then use circumcircle, if obtuse, use longest side