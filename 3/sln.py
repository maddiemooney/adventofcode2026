def partone(trees):
    squares = 0
    treemap = []
    for i in range(0,len(trees)):
        for j in range(0,len(trees[i])):
            if trees[i][j] == "#":
                treemap.append((i,j))
    for x in range(0,len(treemap)):
        ix = treemap[x][0]
        jx = treemap[x][1]
        for y in range(x+1,len(treemap)):
            iy = treemap[y][0]
            jy = treemap[y][1]
            if iy == ix:
                diff = abs(jx-jy)
                if (ix+diff,jx) in treemap and (iy+diff,jy) in treemap:
                    squares += 1
    return squares

def parttwo(trees):
    treeset = set()
    for i in range(len(trees)):
        for j in range(len(trees[i])):
            if trees[i][j] == "#":
                treeset.add((i, j))
    treemap = list(treeset)
    squares = set()

    for x in range(len(treemap)):
        for y in range(x + 1, len(treemap)):
            dr = treemap[y][0] - treemap[x][0]
            dc = treemap[y][1] - treemap[x][1]

            # two perpendicular offsets, one for each side of the edge x-y
            for rr, rc in [(-dc, dr), (dc, -dr)]:
                p3 = (treemap[y][0] + rr, treemap[y][1] + rc)
                p4 = (treemap[x][0] + rr, treemap[x][1] + rc)
                if p3 in treeset and p4 in treeset:
                    squares.add(frozenset([treemap[x], treemap[y], p3, p4]))

    return len(squares)

with open("test.txt","r") as file1:
    trees = [line.strip() for line in file1.readlines()]

print(partone(trees))
print(parttwo(trees))