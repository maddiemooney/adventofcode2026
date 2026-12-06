from itertools import product
from collections import deque

def partone(buttons):
    results = set()
    results.add(0)
    all_combinations = list(product(buttons, repeat=3))
    for combo in all_combinations:
        num = 0
        for button in combo:
            if button == "[9]":
                num = int(str(num)+'9')
            elif button == "[8]":
                num = int(str(num)+'8')
            elif button == "[*7]":
                num *= 7
            elif button == "[*5]":
                num *= 5
            elif button == "[*9]":
                num *= 9
            elif button == "[/2]":
                num //= 2
            elif button == "[0->2]":
                num = int(str(num).replace('0','2'))
            elif button == "[1->9]":
                num = int(str(num).replace('1','9'))
            elif button == "[oct]":
                num = int(format(num, 'o'))
            elif button == "[bksp]":
                num = int(str(num)[:len(str(num))-1]) if len(str(num)) > 1 else 0
            else:
                print(button)
        results.add(num)
    return sum(results)

def parttwo(buttons):
    visited = set()
    queue = deque([0])
    while queue:
        num = queue.popleft()
        visited.add(num)

        for button in buttons:
            next_num = num
            if button == "[9]":
                next_num = int(str(num)+'9')
            elif button == "[8]":
                next_num = int(str(num)+'8')
            elif button == "[*7]":
                next_num = num * 7
            elif button == "[*5]":
                next_num = num * 5
            elif button == "[*9]":
                next_num = num * 9
            elif button == "[/2]":
                next_num = num // 2
            elif button == "[0->2]":
                next_num = int(str(num).replace('0','2'))
            elif button == "[1->9]":
                next_num = int(str(num).replace('1','9'))
            elif button == "[oct]":
                next_num = int(format(num, 'o'))
            elif button == "[bksp]":
                next_num = int(str(num)[:len(str(num))-1]) if len(str(num)) > 1 else 0
            else:
                print(button)

            if len(str(next_num)) <= 4 and next_num not in visited:
                queue.append(next_num)
    return sum(visited)


with open("input.txt","r") as file1:
    buttons = [line.split(" ") for line in file1.readlines()]

print(partone(buttons[0])) #jesus h
print(parttwo(buttons[0]))