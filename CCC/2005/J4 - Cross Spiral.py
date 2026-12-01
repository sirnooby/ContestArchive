#Problem J4: Cross Spiral - 2005 (SirNooby)
width = int(input())
height = int(input())
cut_width = int(input())
cut_height = int(input())
steps = int(input())

position = (0, cut_width)
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
orientation = 0
grid = [[0] * width for i in range(height)]

for i in range(height):
    for v in range(width):
        if i < cut_height and v < cut_width:
            grid[i][v] = 1
        elif i < cut_height and v >= (width - cut_width):
            grid[i][v] = 1
        elif i >= (height - cut_height) and v >= (width - cut_width):
            grid[i][v] = 1
        elif i >= (height - cut_height) and v < cut_width:
            grid[i][v] = 1

grid[0][cut_width] = 1

for i in range(steps):
    x, y = position[0], position[1]

    for direction in (3, 0, 1, 2):
        new_orientation = (orientation + direction) % 4
        dx, dy = directions[new_orientation]
        new_x, new_y = x + dx, y + dy

        if 0 <= new_x < height and 0 <= new_y < width and grid[new_x][new_y] == 0:
            orientation = new_orientation
            position = (new_x, new_y)
            grid[x][y] = 1
            break

print(position[1] + 1)
print(position[0] + 1)