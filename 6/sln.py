from collections import defaultdict, deque
from math import isqrt

def parse(lines):
    lights = {} # key is the light, value is the neighbors
    for line in lines:
        light = line.split("-")[0]
        neighbors = set(line.split("-")[1].split(","))
        if light not in lights:
            lights[light] = neighbors
        else:
            lights[light].update(neighbors)
        for neighbor in neighbors:
            if neighbor not in lights:
                lights[neighbor] = {light}
            else:
                lights[neighbor].add(light)
    return lights

def peel(lights):
    corners = {k: v for k, v in lights.items() if len(v) == 2}
    edges = {k: v for k, v in lights.items() if len(v) == 3}
    middles = {k: v for k, v in lights.items() if len(v) == 4}
    for k, v in middles.items():
        for n in list(v):
            if n in edges or n in corners:
                middles[k].remove(n)
    return middles

def getdistances(lights, start):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        for neighbors in lights[cur]:
            if neighbors not in distances:
                distances[neighbors] = distances[cur] + 1
                queue.append(neighbors)
    return distances

def getcoords(lights):
    N = isqrt(len(lights))
    corners = [l for l, nbs in lights.items() if len(nbs) == 2]

    A = corners[0]
    dA = getdistances(lights, A)
    B = next(c for c in corners if dA[c] == N - 1)
    dB = getdistances(lights, B)

    coords = {}
    for light in lights:
        y = (dA[light] + dB[light] - (N - 1)) // 2
        x = dA[light] - y
        coords[light] = (x, y)
    return coords

def aligncoords(lights, targets):
    coords = getcoords(lights)

    orientations = [
        lambda x, y: (x, y),
        lambda x, y: (-x, y),
        lambda x, y: (x, -y),
        lambda x, y: (-x, -y),
        lambda x, y: (y, x),
        lambda x, y: (-y, x),
        lambda x, y: (y, -x),
        lambda x, y: (-y, -x),
    ]

    for f in orientations:
        fx, fy = f(*coords["1"])
        tx, ty = targets["1"][0] - fx, targets["1"][1] - fy

        def place(light):
            px, py = f(*coords[light])
            return (px + tx, py + ty)

        if all(place(l) == targets[l] for l in targets):
            return place("2026")

def partone(lines):
    lights = parse(lines)

    while len(lights) > 1:
        lights = peel(lights)

    return lights

def parttwo(lines):
    targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    lights = parse(lines)
    return aligncoords(lights, targets)

with open("input.txt","r") as file1:
    lines = [line.strip() for line in file1.readlines()]

print(partone(lines))
print(parttwo(lines))
