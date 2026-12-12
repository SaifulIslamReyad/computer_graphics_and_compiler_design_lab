# Import matplotlib.pyplot for 2D plotting/visualization of rasterized circle points (Computer Graphics, raster display)
import matplotlib.pyplot as plt



# Function: plot_circle_points
# Purpose: Apply 8-way symmetry of a circle to generate all 8 octant/ symmetric points from (x,y) on the circle
# Inputs:
#   xc, yc - center coordinates of the circle (integer/float in raster space)
#   x, y   - coordinates of a point in the first octant relative to center (from circle algorithm)
#   points - list to append generated points to (passed by reference)
# Theoretical note: A circle is symmetric about both axes and both diagonals, so if (x,y) satisfies x^2+y^2 = r^2,
# then all (±x,±y), (±y,±x) also lie on the circle. 8-way symmetry allows generating only points in 1/8th arc.
def plot_circle_points(xc, yc, x, y, points):
    # Append all 8 symmetric points using 8-way symmetry of the circle
    points.extend([
        (xc + x, yc + y),      # Octant 1: (x,y)
        (xc - x, yc + y),      # Octant 2: (-x,y)
        (xc + x, yc - y),      # Octant 4: (x,-y)  (note order matches original)
        (xc - x, yc - y),      # Octant 3: (-x,-y)
        (xc + y, yc + x),      # Octant 1' via (y,x)
        (xc - y, yc + x),      # Octant 2'
        (xc + y, yc - x),      # Octant 4'
        (xc - y, yc - x)       # Octant 3'
    ])



# Function: bresenham_circle
# Purpose: Draw/generate circle points using Bresenham's Circle Algorithm (integer arithmetic optimized)
# Inputs: xc,yc - center; r - radius
# Returns: list of (x,y) points on the circle (all octants via symmetry)
# Theoretical background:
# - Bresenham's algorithm uses the circle equation f(x,y)=x^2+y^2 - r^2 = 0
# - Decision parameter d tracks position relative to circle: for each step, choose pixel closer to true circle
# - Initial point (0,r). Decision parameter d = 3 - 2r (derived from f(x+1,y-0.5)-f(x,y)?)
# - Midpoint/decision: at (x,y), next point can be (x+1,y) if inside (d<0) or (x+1,y-1) if outside (d>=0)
# - Updates use only integer additions/multiplications by small constants (efficient for rasterization)
def bresenham_circle(xc, yc, r):
    # Initialize algorithm: start at (0, r) in first octant
    x = 0        # current x coordinate in first octant (relative)
    y = r        # current y coordinate in first octant (relative)
    # Decision parameter for Bresenham's circle: d_k = f(x_k+1, y_k-0.5) or standard form d = 3 - 2r
    d = 3 - 2 * r

    # List to collect all circle points
    points = []

    # Iterate while x <= y to cover first octant up to line y=x (8-way symmetry covers rest)
    while x <= y:
        # Generate all 8 symmetric points for current (x,y)
        plot_circle_points(xc, yc, x, y, points)

        # Update decision parameter and select next point
        if d < 0:
            # Choose point (x+1, y): inside or on the circle (closer)
            # d_{k+1} = d_k + 4*x + 6
            d = d + 4 * x + 6
        else:
            # Choose point (x+1, y-1): outside the circle, move down
            # d_{k+1} = d_k + 4*(x-y) + 10
            d = d + 4 * (x - y) + 10
            y -= 1        # Decrement y (move towards center vertically)

        x += 1        # Increment x in each step

    return points



# Function: midpoint_circle
# Purpose: Draw/generate circle points using Midpoint Circle Algorithm (similar to Bresenham, midpoint criterion)
# Inputs: xc,yc - center; r - radius
# Returns: list of (x,y) points
# Theoretical background:
# - Uses circle function f(x,y)=x^2 + y^2 - r^2. For a point, f<0 inside, f>0 outside, f==0 on circle.
# - Midpoint between (x+1,y) and (x+1,y-1) is tested: p = f(x+1, y-0.5) = (x+1)^2 + (y-0.5)^2 - r^2
# - If p < 0, midpoint inside circle => pixel (x+1,y) is closer; if p >= 0, (x+1,y-1) closer
# - Decision parameter p initialized as p = 1 - r (for (0,r))
def midpoint_circle(xc, yc, r):
    # Initialize
    x = 0        # relative x
    y = r        # relative y
    # Initial decision parameter for midpoint circle algorithm
    p = 1 - r

    # Collect points
    points = []

    # First octant
    while x <= y:
        # Plot symmetric points
        plot_circle_points(xc, yc, x, y, points)

        x += 1        # Move to next x

        # Update decision parameter based on midpoint
        if p < 0:
            # Midpoint inside circle: choose (x+1,y)
            # p_{k+1} = p_k + 2*x_{k+1} + 1
            p = p + 2 * x + 1
        else:
            # Midpoint outside or on circle: choose (x+1,y-1)
            y -= 1        # Move down
            # p_{k+1} = p_k + 2*x_{k+1} + 1 - 2*y_{k+1}
            p = p + 2 * (x - y) + 1

    return points


# Circle parameters (in pixel coordinates for visualization)
xc = 250  # Center x
yc = 250  # Center y
r = 100   # Radius

# Generate points using both algorithms
bres_points = bresenham_circle(xc, yc, r)      # Bresenham's circle
mid_points = midpoint_circle(xc, yc, r)        # Midpoint circle

# Visualization
plt.figure(figsize=(8, 8))  # Create square figure for equal aspect

# Plot Midpoint circle points (using 'x' marker)
x2, y2 = zip(*mid_points)   # Unpack points
plt.scatter(x2, y2, s=5, marker="x", label="Midpoint")

# Plot Bresenham circle points (using default marker)
x1, y1 = zip(*bres_points)  # Unpack points
plt.scatter(x1, y1, s=5, label="Bresenham")

# Configure plot
plt.title("Bresenham vs Midpoint Circle Algorithm")  # Title
plt.xlabel("X")                                      # X-axis label
plt.ylabel("Y")                                      # Y-axis label

plt.axis("equal")      # Equal scaling for circular shape
plt.grid(True)         # Show grid
plt.legend()           # Show legend

plt.show()             # Display plot


