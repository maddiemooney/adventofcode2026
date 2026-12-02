def partone(program):
    waypoints = "roygbv"
    distance = 0
    cur = 0
    for i in program:
        nxt = waypoints.index(i)
        distance += (nxt - cur) % 6 or 6
        cur = nxt
    return distance

def parttwo(program):
    custom_order = "rvbgyo"
    order_map = {char: idx for idx, char in enumerate(custom_order)}
    sorted_program = sorted(program, key=order_map.get)
    return partone(sorted_program)


with open("input.txt","r") as file1:
    program = file1.read().strip()

print(partone(program))
print(parttwo(program))
