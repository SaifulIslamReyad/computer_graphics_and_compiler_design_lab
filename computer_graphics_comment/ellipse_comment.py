# Import matplotlib for plotting
import matplotlib.pyplot as plt


# Function: plot_ellipse_points
# Purpose: Generate 4 symmetric points for ellipse using 4-way symmetry
# Ellipse x^2/a^2 + y^2/b^2 = 1 is symmetric about both axes
# For point (x,y) in first quadrant, symmetric points are (±x,±y)
def plot_ellipse_points(xc, yc, x, y, points):
    points.extend([
        (xc + x, yc + y),      # (x,y)
        (xc - x, yc + y),      # (-x,y)
        (xc + x, yc - y),      # (x,-y)
        (xc - x, yc - y)       # (-x,-y)
    ])


# Function: midpoint_ellipse
# Purpose: Draw ellipse using Midpoint Ellipse Algorithm
# Divides ellipse into two regions:
# Region 1: where slope of ellipse is <= -1 in first quadrant (uses decision parameter p1)
# Region 2: where slope > -1 (uses decision parameter p2)
# Uses rx, ry as semi-axes
def midpoint_ellipse(xc, yc, rx, ry):
    points = []  # List to collect all points

    x = 0      # Initial x
    y = ry     # Initial y (top of ellipse)

    # Precompute squares
    rx2 = rx * rx  # a^2
    ry2 = ry * ry  # b^2

    # Decision parameter for region 1
    # p1 = ry^2 - rx^2*ry + 0.25*rx^2 (initial value)
    p1 = ry2 - (rx2 * ry) + (0.25 * rx2)

    # Derivatives/increments
    dx = 2 * ry2 * x  # 2*b^2*x
    dy = 2 * rx2 * y  # 2*a^2*y

    # REGION 1: dx < dy (slope condition for region 1)
    while dx < dy:

        # Plot 4 symmetric points
        plot_ellipse_points(xc, yc, x, y, points)

        x += 1        # Increment x
        dx = dx + 2 * ry2  # Update dx

        if p1 < 0:
            # Midpoint inside ellipse: choose (x+1, y)
            p1 = p1 + dx + ry2
        else:
            # Midpoint outside: choose (x+1, y-1)
            y -= 1        # Decrement y
            dy = dy - 2 * rx2  # Update dy
            p1 = p1 + dx - dy + ry2

    # Decision parameter for region 2
    # p2 = b^2*(x+0.5)^2 + a^2*(y-1)^2 - a^2*b^2
    p2 = (
        ry2 * (x + 0.5) * (x + 0.5)
        + rx2 * (y - 1) * (y - 1)
        - rx2 * ry2
    )

    # REGION 2
    while y >= 0:

        # Plot symmetric points
        plot_ellipse_points(xc, yc, x, y, points)

        y -= 1        # Decrement y
        dy = dy - 2 * rx2  # Update dy

        if p2 > 0:
            # Midpoint outside: choose (x, y-1)
            p2 = p2 + rx2 - dy
        else:
            # Midpoint inside: choose (x+1, y-1)
            x += 1        # Increment x
            dx = dx + 2 * ry2  # Update dx
            p2 = p2 + dx - dy + rx2

    return points



# Define multiple ellipses: (xc, yc, rx, ry)
ellipses = [
    (150, 150, 80, 50),    # Ellipse 1
    (350, 150, 100, 60),   # Ellipse 2
    (550, 150, 70, 100),   # Ellipse 3
    (200, 400, 120, 70),   # Ellipse 4
    (500, 400, 90, 120)    # Ellipse 5
]


# Plotting
plt.figure(figsize=(10, 8))

# Draw each ellipse
for xc, yc, rx, ry in ellipses:

    points = midpoint_ellipse(xc, yc, rx, ry)  # Generate points

    x, y = zip(*points)  # Unpack

    plt.scatter(x, y, s=5)  # Plot points


# Configure plot
plt.title("5 Ellipses - Midpoint Ellipse Drawing Algorithm")

plt.xlabel("X")
plt.ylabel("Y")

plt.axis("equal")   # Equal aspect ratio for correct ellipse shape
plt.grid(True)      # Show grid

plt.show()

