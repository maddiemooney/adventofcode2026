from fractions import Fraction
def traverse(instructions, cur):

    if "at" in cur:
        # i think just parse separately?
        #print("AT!", cur)
        return cur

    elif "from" in cur:
        #print("FROM!", cur)
        # parse to get what it's from
        distance, point = cur.split("from")
        point = point.strip()
        xdist, ydist = distance.split(",")
        #print(xdist, ydist)

        # get the coords of that point
        pcoords = traverse(instructions,instructions[point])
        px, py = pcoords.split(",")
        px = px.split(" ")[1] #removes the 'at'

        # calculate how far i'm from it
        if "+" in xdist:
            x = int(px) + int(xdist[1:])
        else:
            x = int(px) - int(xdist[1:])

        if "+" in ydist:
            y = int(py) + int(ydist[1:])
        else:
            y = int(py) - int(ydist[1:])


        return f"at {x},{y}"

    elif "between" in cur:
        #print("BETWEEN!", cur)
        # parse to get what it's in between
        point1, point2 = cur.split("and")
        point1 = point1.split("between")[1].strip()
        point2 = point2.strip()
        #print("splitting off to: ",(point1, point2))

        # get the coords of each point
        p1coords = traverse(instructions, instructions[point1])
        p2coords = traverse(instructions, instructions[point2])

        px, py = p1coords.split(",")
        px = px.split(" ")[1] #removes the 'at'
        p2x, p2y = p2coords.split(",")
        p2x = p2x.split(" ")[1] #removes the 'at'

        # get the halfway point
        halfwayx = (int(px) + int(p2x)) // 2
        halfwayy = (int(py) + int(p2y)) // 2

        return f"at {halfwayx},{halfwayy}"
    else:
        return "this is bad"

def parse(lines):
    eqs = []
    for line in lines:
        location, description = line.split("is")
        location = location.strip()
        description = description.strip()

        if "at" in description:
            x,y = description.split(",")
            x = int(x.split(" ")[1].strip())
            y = int(y.strip())
            eq = ({location : 1}, (x,y))
            eqs.append(eq)

        elif "from" in description:
            distance, point = description.split("from")
            point = point.strip()
            xdist, ydist = distance.split(",")
            xdist = int(xdist)
            ydist = int(ydist)
            eq = ({location : 1, point : -1}, (xdist, ydist))
            eqs.append(eq)

        elif "between" in description:
            point1, point2 = description.split("and")
            point1 = point1.split("between")[1].strip()
            point2 = point2.strip()
            eq = ({location : 2, point1 : -1, point2 : -1}, (0,0))
            eqs.append(eq)

    return eqs


def solve(eqs):
    """
    Sparse Gaussian elimination with exact Fractions.
    Each row is (coeffs: {name: Fraction}, rhs: (Fraction, Fraction)).
    Repeatedly pick a row, choose one of its variables as the pivot, and
    eliminate that variable from every other row. At the end, any row
    reduced to a single variable gives that variable's value.
    """
    rows = [({k: v for k, v in c.items()}, (rx, ry)) for c, (rx, ry) in eqs]
    # variable -> set of row ids that mention it, so elimination stays sparse
    where = {}
    for i, (c, _) in enumerate(rows):
        for v in c:
            where.setdefault(v, set()).add(i)
    pivoted = set()
    for i in range(len(rows)):
        c, r = rows[i]
        cand = [v for v in c if v not in pivoted]
        if not cand:
            continue  # redundant row (a consistent duplicate); skip
        p = min(cand, key=lambda v: len(where[v]))  # fewest other rows -> less fill-in
        pivoted.add(p)
        pc = c[p]
        for j in list(where[p]):
            if j == i:
                continue
            cj, rj = rows[j]
            f = cj[p] / pc
            for v, cv in c.items():
                nv = cj.get(v, 0) - f * cv
                if nv == 0:
                    if v in cj:
                        del cj[v]
                        where[v].discard(j)
                else:
                    if v not in cj:
                        where.setdefault(v, set()).add(j)
                    cj[v] = nv
            rows[j] = (cj, (rj[0] - f * r[0], rj[1] - f * r[1]))
    known = {}
    for c, (rx, ry) in rows:
        if len(c) == 1:
            (v, cv), = c.items()
            known[v] = (rx / cv, ry / cv)
    return known

def partone(lines):
    # parse
    instructions = {}
    for line in lines:
        location, description = line.split("is")
        instructions[location.strip()] = description.strip()

    # traverse
    cur = instructions["SHOVEL"]
    while not "at" in cur:
        cur = traverse(instructions, instructions["SHOVEL"])

    return cur

def parttwo(lines):
    eqs = parse(lines)
    known = solve(eqs)
    x,y = known["X"]
    return (x,y)

with open("input.txt","r") as file1:
    lines = [line.strip() for line in file1.readlines()]

print(partone(lines))
print(parttwo(lines))

