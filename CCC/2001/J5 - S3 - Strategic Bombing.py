#Problem J5 - S3: Strategic Bombing - 2001 (SirNooby)
graph = {}
roads = []
disconnected = 0

while True:
    road = input()
    start, end = road[0], road[1]

    if road == "**":
        break
    
    roads.append([start, end])

    graph.setdefault(start, []).append(end)
    graph.setdefault(end, []).append(start)

for road in roads:
    graph[road[0]].remove(road[1])
    graph[road[1]].remove(road[0])

    visited = set()
    stack = ["A"]
    found = False

    if "A" in graph:
        while stack:
            node = stack.pop()
            if node not in visited:
                if node == "B":
                    found = True
                visited.add(node)
                for i in graph[node]:
                    if i not in visited:
                        stack.append(i)
    
    if not found:
        print(road[0] + road[1])
        disconnected += 1 

    graph.setdefault(road[0], []).append(road[1])
    graph.setdefault(road[1], []).append(road[0])

if disconnected > 0:
    print("There are " + str(disconnected) + " disconnecting roads.")
else:
    print("There are 0 disconnecting roads.")
