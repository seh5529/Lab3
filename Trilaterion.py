import numpy as np
import matplotlib.pyplot as plt
from sympy import symbols, expand, Poly

# Inputs - three known points and measure distances: P1=(x1, y1), r1;  P2=(x2, y2), r2;  P3=(x3, y3), r3
# Output - unknown point: U = (x, y)

# 1) Start from the three circle equations (conceptual):
#    (x - x1)^2 + (y - y1)^2 = r1^2
#    (x - x2)^2 + (y - y2)^2 = r2^2
#    (x - x3)^2 + (y - y3)^2 = r3^2

# 2) Subtract the first equation from the others to remove squares 
#    and create linear equations:
#    (Eq2 − Eq1):
#      2(x2 - x1)x + 2(y2 - y1)y = r1^2 - r2^2 - x1^2 + x2^2 - y1^2 + y2^2
#    (Eq3 − Eq1):
#      2(x3 - x1)x + 2(y3 - y1)y = r1^2 - r3^2 - x1^2 + x3^2 - y1^2 + y3^2

# 3) define coefficients for the 2×2 linear system a*x + b*y = c, d*x + e*y = f

# a = 2*(x2 - x1)
# b = 2*(y2 - y1)
# c = r1^2 - r2^2 - x1^2 + x2^2 - y1^2 + y2^2

# d = 2*(x3 - x1)
# e = 2*(y3 - y1)
# f = r1^2 - r3^2 - x1^2 + x3^2 - y1^2 + y3^2

# # 4) Solve the 2×2 system with Cramer's Rule:
# #det stands for the determinant of the coefficient matrix of the system.
# det = a*e - b*d
# x   = (c*e - b*f) / det
# y   = (a*f - c*d) / det

# #Return the position:
# return (x, y)


x1,y1,r1 = 2,2,3
x2,y2,r2 = 8,2,3
x3,y3,r3 = 5,8,4
#make a circle of resoltuion 400
t = np.linspace(0, 2*np.pi, 400)

#make circles center at x, y, radius r, and angle t
C1 = (x1+ r1*np.cos(t), y1 + r1 *np.sin(t))
C2 = (x2+ r2*np.cos(t), y2 + r2 *np.sin(t))
C3 = (x3+ r3*np.cos(t), y3 + r3 *np.sin(t))



#step 2 - subtract circles to make them linear
#create symbols
x, y = symbols ('x y')


#circles in test form, to see if point is on, out, or inside circle

eq1 = (x - x1)**2 + (y - y1)**2 - r1**2
eq2 = (x - x2)**2 + (y - y2)**2 - r2**2
eq3 = (x - x3)**2 + (y - y3)**2 - r3**2

#multiplying out the squares to get plain powers of x and y
#expand
#subtract 1 from 2, 1 from 3
line1 = expand(eq2 - eq1)
line2 = expand(eq3 - eq1)


#step 3
a = 2*(x2 - x1)
b = 2*(y2 - y1)
#how big circles are and where they sit after subtraction
c = r1**2 - r2**2 - x1**2 + x2**2 - y1**2 + y2**2


d = 2*(x3 - x1)
e = 2*(y3 - y1)
f = r1**2 - r3**2 - x1**2 + x3**2 - y1**2 + y3**2

# # 4) Solve the 2×2 system with Cramer's Rule:
# #det stands for the determinant of the coefficient matrix of the system.
det = a*e - b*d
x_sol = (c*e - b*f) / det
y_sol = (a*f - c*d) / det




#-------------- Step 4 Plotting - this code is given to the students

# --- Visualize circles, lines, and final solution ---

fig, ax = plt.subplots(figsize=(6.5, 6.5))

# circles
ax.plot(*C1, label='Circle 1')
ax.plot(*C2, label='Circle 2')
ax.plot(*C3, label='Circle 3')

# centers
ax.scatter([x1, x2, x3], [y1, y2, y3], s=50, zorder=3, label='Centers')
for (cx, cy, name) in [(x1, y1, 'C1'), (x2, y2, 'C2'), (x3, y3, 'C3')]:
    ax.annotate(name, (cx, cy), textcoords="offset points", xytext=(6,6))

# lines from a*x + b*y = c and d*x + e*y = f
xmin = min(x1-r1, x2-r2, x3-r3) - 1
xmax = max(x1+r1, x2+r2, x3+r3) + 1
ymin = min(y1-r1, y2-r2, y3-r3) - 1
ymax = max(y1+r1, y2+r2, y3+r3) + 1
xx = np.linspace(xmin, xmax, 400)

def plot_line(A,B,C,label):
    if B != 0:                      # y = (-A/B)*x + (C/B)
        yy = (-A/B)*xx + (C/B)
        ax.plot(xx, yy, '--', linewidth=1.8, label=label)
    elif A != 0:                    # vertical line: x = C/A
        xv = C/A
        ax.plot([xv, xv], [ymin, ymax], '--', linewidth=1.8, label=label)

plot_line(a, b, c, 'Line 1 (C2 − C1)')
plot_line(d, e, f, 'Line 2 (C3 − C1)')

# final solution point
ax.scatter([x_sol], [y_sol], s=80, marker='*', zorder=4, label='Solution')
ax.annotate(f"({float(x_sol):.2f}, {float(y_sol):.2f})",
            (float(x_sol), float(y_sol)), textcoords="offset points", xytext=(8,8))

# cosmetics
ax.set_aspect('equal', adjustable='box')
ax.set_xlim(xmin, xmax); ax.set_ylim(ymin, ymax)
ax.grid(True, linewidth=0.5, alpha=0.4)
ax.set_xlabel('x'); ax.set_ylabel('y')
ax.set_title('Trilateration: Circles → Linear Lines → Intersection')

# optional: small text box with the two line equations
ax.text(0.02, 0.02,
        f"Line 1: {a}·x + {b}·y = {c}\nLine 2: {d}·x + {e}·y = {f}",
        transform=ax.transAxes, fontsize=9, bbox=dict(facecolor='white', alpha=0.7, edgecolor='none'))

ax.legend(loc='best', fontsize=9)
plt.show()