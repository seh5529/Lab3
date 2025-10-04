#------------------------
# Code snippets for doing plots at each step
# Add these code blocks at the end of the code done together
# All use import matplotlib.pyplot as plt
#------------------------


#-------------- Step 1 Plotting

fig, ax = plt.subplots()
label1 = f"(x-{x1})²+(y-{y1})²={r1}²"
label2 = f"(x-{x2})²+(y-{y2})²={r2}²"
label3 = f"(x-{x3})²+(y-{y3})²={r3}²"

#*  Python’s unpacking operator.
#*C1 unpacks that tuple into two separate arguments: array_of_x_values, array_of_y_values
ax.plot(*C1, '--', label=label1)
ax.plot(*C2, '--', label=label2)
ax.plot(*C3, '--', label=label3)

# Show anchor points
ax.plot([x1,x2,x3], [y1,y2,y3], 'ro')
for (x,y,lbl) in [(x1,y1,'P1'), (x2,y2,'P2'), (x3,y3,'P3')]:
    ax.text(x+0.15, y+0.15, lbl)

ax.set_aspect('equal', adjustable='box')
ax.set_xlim(0, 12); ax.set_ylim(0, 12)
ax.set_title('Circles from Their Equations')
ax.legend()
plt.show()

#-------------- Step 2 Plotting 

# --- Helper to plot a line a*x + b*y + c = 0 ---
def plot_line(expr, ax, x_min=0, x_max=12, **kw):
    poly = Poly(expr, x, y)
    a = float(poly.coeff_monomial(x))
    b = float(poly.coeff_monomial(y))
    c = float(poly.coeff_monomial(1))
    xs = np.linspace(x_min, x_max, 200)
    if abs(b) > 1e-12:
        ys = -(a*xs + c)/b
        ax.plot(xs, ys, **kw)
    else:
        x_const = -c/a
        ax.axvline(x_const, **kw)

# --- Plot circles + lines ---
fig, ax = plt.subplots(figsize=(7,7))
ax.plot(*C1, '--', label=f"(x-{x1})²+(y-{y1})²={r1}²")
ax.plot(*C2, '--', label=f"(x-{x2})²+(y-{y2})²={r2}²")
ax.plot(*C3, '--', label=f"(x-{x3})²+(y-{y3})²={r3}²")

plot_line(line1, ax, color='green',  label='Line: (Circle2 − Circle1)')
plot_line(line2, ax, color='purple', label='Line: (Circle3 − Circle1)')

# Anchor points
ax.scatter([x1,x2,x3], [y1,y2,y3], c='red')
for (xx,yy,lbl) in [(x1,y1,'P1'),(x2,y2,'P2'),(x3,y3,'P3')]:
    ax.text(xx+0.15, yy+0.15, lbl)

ax.set_aspect('equal', adjustable='box')
ax.set_xlim(0, 12); ax.set_ylim(0, 12)
ax.set_title("Circles and Linear Equations (from subtraction)")
ax.legend()
plt.show()


#-------------- Step 3 Plotting 

# --- Minimal visualization add-on (paste below your last line) ---

# 1) Quick text output to review results at this point
print("\nCoefficients:")
print(f"a={a}, b={b}, c={c}   ->  a*x + b*y = c")
print(f"d={d}, e={e}, f={f}   ->  d*x + e*y = f")

def slope_intercept(A,B,C):
    return (None, None) if B == 0 else (-A/B, C/B)

m1,b1 = slope_intercept(a,b,c)
m2,b2 = slope_intercept(d,e,f)
print("\nLines (slope-intercept when possible):")
print("Line 1:", "vertical (x = c/a)" if m1 is None else f"y = {m1}*x + {b1}")
print("Line 2:", "vertical (x = f/d)" if m2 is None else f"y = {m2}*x + {b2}")

# 2) Plot circles + centers + derived lines
fig, ax = plt.subplots(figsize=(6.5, 6.5))

# circles
ax.plot(*C1, label='Circle 1')
ax.plot(*C2, label='Circle 2')
ax.plot(*C3, label='Circle 3')

# centers
ax.scatter([x1,x2,x3],[y1,y2,y3], s=50, zorder=3, label='Centers')
for (cx,cy,name) in [(x1,y1,'C1'), (x2,y2,'C2'), (x3,y3,'C3')]:
    ax.annotate(name, (cx,cy), textcoords="offset points", xytext=(6,6))

# plotting window
xmin = min(x1-r1, x2-r2, x3-r3) - 1
xmax = max(x1+r1, x2+r2, x3+r3) + 1
ymin = min(y1-r1, y2-r2, y3-r3) - 1
ymax = max(y1+r1, y2+r2, y3+r3) + 1
xx = np.linspace(xmin, xmax, 400)

def plot_line(A,B,C,label):
    if B != 0:  # y = (-A/B)x + (C/B)
        yy = (-A/B)*xx + (C/B)
        ax.plot(xx, yy, '--', linewidth=1.8, label=label)
    elif A != 0:  # vertical: x = C/A
        xv = C/A
        ax.plot([xv, xv], [ymin, ymax], '--', linewidth=1.8, label=label)

plot_line(a,b,c,'Line 1 (C2 − C1)')
plot_line(d,e,f,'Line 2 (C3 − C1)')

ax.set_aspect('equal', adjustable='box')
ax.set_xlim(xmin, xmax); ax.set_ylim(ymin, ymax)
ax.grid(True, linewidth=0.5, alpha=0.4)
ax.set_xlabel('x'); ax.set_ylabel('y')
ax.set_title('Trilateration: Circles and Derived Linear Lines')
ax.legend(loc='best', fontsize=9)
plt.show()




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