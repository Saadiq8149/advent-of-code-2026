import numpy as np

constants = {}

with open("input.txt") as f:
    lines = [line.strip("\n") for line in f]

for line in lines:
    if "at" in line:
        x = line.split(" ")
        constants[x[0]] = (int(x[-1].split(",")[0]), int(x[-1].split(",")[1]))

variables = set()
for line in lines:
    if "at" in line:
        continue
    x = line.split(" ")
    if "between" in line:
        if x[0] not in constants:
            variables.add(x[0])
        if x[-1] not in constants:
            variables.add(x[-1])
        if x[-3] not in constants:
            variables.add(x[-3])
    else:
        if x[0] not in constants:
            variables.add(x[0])
        if x[-1] not in constants:
            variables.add(x[-1])

variables = {x: i for i, x in enumerate(variables)}
X1, X2 = [], []
y1, y2 = [], []

for line in lines:
    if "at" in line:
        continue
    x = line.split(" ")

    X1.append([0] * len(variables))
    X2.append([0] * len(variables))
    if "between" in line:
        c1, c2 = 0, 0
        if x[0] not in constants:
            X1[-1][variables[x[0]]] = 1
            X2[-1][variables[x[0]]] = 1
        else:
            c1 += -constants[x[0]][0]
            c2 += -constants[x[0]][1]
        if x[-1] not in constants:
            X1[-1][variables[x[-1]]] = -0.5
            X2[-1][variables[x[-1]]] = -0.5
        else:
            c1 += constants[x[-1]][0] / 2
            c2 += constants[x[-1]][1] / 2
        if x[-3] not in constants:
            X1[-1][variables[x[-3]]] = -0.5
            X2[-1][variables[x[-3]]] = -0.5
        else:
            c1 += constants[x[-3]][0] / 2
            c2 += constants[x[-3]][1] / 2
        y1.append(c1)
        y2.append(c2)
    else:
        c1, c2 = int(x[2].split(",")[0]), int(x[2].split(",")[1])
        if x[0] not in constants:
            X1[-1][variables[x[0]]] = 1
            X2[-1][variables[x[0]]] = 1
        else:
            c1 += -constants[x[0]][0]
            c2 += -constants[x[0]][1]
        if x[-1] not in constants:
            X1[-1][variables[x[-1]]] = -1
            X2[-1][variables[x[-1]]] = -1
        else:
            c1 += constants[x[-1]][0]
            c2 += constants[x[-1]][1]
        y1.append(c1)
        y2.append(c2)

X = np.array(X1)
Y = np.column_stack((y1, y2))

S = np.linalg.lstsq(X, Y, rcond=None)[0]

for v, i in variables.items():
    if v == "X":
        print(S[i])
