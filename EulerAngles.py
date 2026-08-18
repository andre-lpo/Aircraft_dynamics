from sympy import *
import numpy as np

init_printing()

x = 1

theta1 = symbols('theta1')
theta2 = symbols('theta2')
theta3 = symbols('theta3')

Rtheta1 = Matrix([[cos(theta1) , -sin(theta1), 0],
                  [sin(theta1) , cos(theta1), 0],
                  [0 , 0 , 1]])

Rtheta2 = Matrix([[cos(theta2) , 0, sin(theta2)],
                  [0 , 1, 0],
                  [-sin(theta2) , 0 , cos(theta2)]])

Rtheta3 = Matrix([[1 , 0, 0],
                  [0 , cos(theta3), -sin(theta3)],
                  [0 , sin(theta3) , cos(theta3)]])


M = Rtheta1*Rtheta2*Rtheta3
simplify(M.T*M)
simplify(M.T*M -eye(3))

pprint(M)

#pprint(Rtheta1)
#print("")
#pprint(Rtheta2)
#print("")
#pprint(Rtheta3)