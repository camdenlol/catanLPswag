from scipy.optimize import linprog
import numpy as np

wood = 8
sheep = 8
brick = 8
wheat = 20
ore = 20
M = 10000

# x = [settlement, city, development, longest_road, largest_army, roads]
A = np.array([[1, 0, 0, 0, 0, 1],  # wood
              [1, 0, 1, 0, 0, 0],  # sheep
              [1, 0, 0, 0, 0, 1],  # brick
              [1, 2, 1, 0, 0, 0],  # wheat
              [0, 3, 1, 0, 0, 0],  # ore
              [0, 0, 0, M, 0, -1],  # activate longest rd
              [0, 0, -0.56, 0, M, 0],  # activate largest army
              [0, 1, 0, 0, 0, 0],  # max num cities
              [0, 0, 1, 0, 0, 0],
              [0, 0, 0, 0, 0, 1],
              [0, 0, 0, 1, 0, 0],
              [0, 0, 0, 0, 1, 0],
              [-1, 1, 0, 0, 0, 0],
              [1, -1, 0, 0, 0, 0]
              ]
             )
b = np.array([wood + 4, sheep + 2, brick + 4, wheat, ore, M - 5, M - 3, 4, 25, 15, 1, 1, 0,
              5])  # wood,sheep, brick ore, road-longest, development-army,numcity,num develop, num roads, one longest, one largest, city comes from conversion of settlement
c = np.array([-1,
              -1,  # not 2 due to the settle being needed
              -1 / 5,
              -2,
              -2,
              0])  # victory points based on x

linprog(c, A, b)



from scipy.optimize import LinearConstraint

b_l = np.full_like(b, -np.inf, dtype=float)

constraints = LinearConstraint(A, b_l, b)

integrality = np.ones_like(c)

from scipy.optimize import milp

res = milp(c=c, constraints=constraints, integrality=integrality)

res