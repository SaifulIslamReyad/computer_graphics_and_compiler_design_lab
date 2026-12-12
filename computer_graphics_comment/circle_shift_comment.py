# Import matplotlib.pyplot for 2D plotting
import matplotlib.pyplot as plt



# Function: plot_circle_points
# Purpose: Generate all 8 symmetric points of a circle using 8-way symmetry
# Inputs: xc,yc (center), x,y (point in first octant), points (list to extend)
# Theoretical: If (x,y) is on circle x^2+y^2=r^2, so are all permutations/sign combinations
def plot_circle_points(xc, yc, x, y, points):
    # Extend points list with 8 symmetric points
    points.extend([
        (xc + x, yc + y),      # (x,y)
        (xc - x, yc + y),      # (-x,y)
        (xc + x, yc - y),      # (x,-y)
        (xc - x, yc - y),      # (-x,-y)
        (xc + y, yc + x),      # (y,x)
        (xc - y, yc + x),      # (-y,x)
        (xc + y, yc - x),      # (y,-x)
        (xc - y, yc - x)       # (-y,-x)
    ])



# Function: bresenham_circle
# Purpose: Bresenham's Circle Algorithm - uses integer arithmetic for rasterization
# Decision parameter: d = 3 - 2r; if d < 0 choose (x+1,y), else (x+1,y-1), update d
def bresenham_circle(xc, yc, r):
    # Initialize in first octant
    x = 0        # Relative x
    y = r        # Relative y
    d = 3 - 2 * r  # Initial decision parameter

    points = []  # Result list

    # Iterate while in first octant region x <= y
    while x <= y:
        # Plot all 8 symmetric points
        plot_circle_points(xc, yc, x, y, points)

        if d < 0:
            # Midpoint inside circle: select (x+1, y)
            d = d + 4 * x + 6
        else:
            # Midpoint outside circle: select (x+1, y-1)
            d = d + 4 * (x - y) + 10
            y -= 1  # Decrement y

        x += 1  # Increment x

    return points



# Function: midpoint_circle
# Purpose: Midpoint Circle Algorithm - tests midpoint between (x+1,y) and (x+1,y-1)
# Initial p = 1-r; if p<0 choose E=(x+1,y), else SE=(x+1,y-1)
def midpoint_circle(xc, yc, r):
    x = 0      # Relative x
    y = r      # Relative y
    p = 1 - r  # Initial decision parameter

    points = []

    while x <= y:
        # Plot symmetric points
        plot_circle_points(xc, yc, x, y, points)

        x += 1  # Increment x

        if p < 0:
            # Choose (x+1, y)
            p = p + 2 * x + 1
        else:
            # Choose (x+1, y-1)
            y -= 1
            p = p + 2 * (x - y) + 1

    return points


# Parameters
xc = 250
yc = 250
r = 100

# Generate circles
bres_points = bresenham_circle(xc, yc, r)
mid_points = midpoint_circle(xc, yc, r)

# Plot
plt.figure(figsize=(8, 8))

# Midpoint points (x marker)
x2, y2 = zip(*mid_points)
plt.scatter(x2, y2, s=5, marker="x", label="Midpoint")

# Bresenham points
x1, y1 = zip(*bres_points)
plt.scatter(x1, y1, s=5, label="Bresenham")

# Labels and display
plt.title("Bresenham vs Midpoint Circle Algorithm")
plt.xlabel("X")
plt.ylabel("Y")
plt.axis("equal")
plt.grid(True)
plt.legend()
plt.show()


