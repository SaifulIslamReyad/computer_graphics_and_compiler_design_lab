# Import OpenCV for image display and drawing
import cv2
# Import NumPy for matrix operations and numerical computations
import numpy as np



# Homogeneous coordinates of cube vertices (8 vertices)
# Each column represents a vertex [x; y; z; w]^T in homogeneous space
# Cube centered/oriented as defined in lab (unit cube scaled/positioned as given)
vertices = np.array([
    [0, 1, 1, 0, 0, 0, 1, 1],  # x coordinates
    [0, 0, 1, 1, 1, 0, 0, 1],  # y coordinates
    [0, 0, 0, 0, 1, 1, 1, 1],  # z coordinates
    [1, 1, 1, 1, 1, 1, 1, 1]   # homogeneous w
], dtype=float)

# Vertex labels for printing
names = ["A", "B", "C", "D", "E", "F", "G", "H"]



# Different camera/view configurations for vanishing point analysis
# Each case defines rotation R, normal/view plane N, camera position C
cases = [
    {
        "id": "1_vanishing_point",
        "title": "Cube Projection - 1 Vanishing Point",
        "R": np.array([0.0, 0.0, 0.0]),      # Reference point/rotation parameter
        "N": np.array([0.0, 0.0, 1.0]),      # View plane normal (parallel projection direction aspect)
        "C": np.array([-1.2, 2.2, -2.5])     # Camera position in 3D space
    },

    {
        "id": "2_vanishing_point",
        "title": "Cube Projection - 2 Vanishing Points (Reference Match)",
        "R": np.array([0.0, 0.0, 0.0]),
        "N": np.array([1.0, 0.0, 1.0]),      # Normal gives 2 vanishing points
        "C": np.array([-2.0, 3.0, -2.0])
    },

    {
        "id": "3_vanishing_point",
        "title": "Cube Projection - 3 Vanishing Points",
        "R": np.array([0.0, 0.0, 0.0]),
        "N": np.array([1.0, -0.35, 1.0]),   # Normal gives 3 vanishing points
        "C": np.array([-2.0, 3.0, -2.0])
    }
]



# Cube face definitions: (vertex indices, face normal, face point for visibility test)
# Each face has 4 vertices in order
cube_faces = [
    ([0, 1, 2, 3], np.array([0, 0, -1]), np.array([0, 0, 0])),  # Face 1
    ([5, 6, 7, 4], np.array([0, 0, 1]),  np.array([0, 0, 1])),  # Face 2
    ([0, 3, 4, 5], np.array([-1, 0, 0]), np.array([0, 0, 0])), # Face 3
    ([1, 6, 7, 2], np.array([1, 0, 0]),  np.array([1, 0, 0])), # Face 4
    ([3, 2, 7, 4], np.array([0, 1, 0]),  np.array([0, 1, 0])), # Face 5
    ([0, 5, 6, 1], np.array([0, -1, 0]), np.array([0, 0, 0])) # Face 6
]



# Canvas dimensions for display
WIDTH = 500
HEIGHT = 520
BORDER = 85

# Window positions for displaying multiple projections
positions = {
    "1_vanishing_point": (20, 60),
    "3_vanishing_point": (535, 60),
    "2_vanishing_point": (1050, 60)
}



# Function: perspective_matrix
# Purpose: Compute perspective projection matrix based on general form
# Uses plane equation concept: for a plane with normal N and some reference point
# Perspective projection from camera C onto plane
# Matrix form depends on parameters (a,b,c)=C, normal N=(nx,ny,nz), reference R
def perspective_matrix(normal, reference, camera):
 
    nx, ny, nz = normal
    a, b, c = camera

    # Compute plane distances
    d0 = np.dot(normal, reference)  # Distance related to reference plane
    d1 = np.dot(normal, camera)     # Distance from camera to plane along normal

    d = d0 - d1

    # Construct perspective projection matrix
    matrix = np.array([
        [d + a * nx, a * ny,       a * nz,       -a * d0],
        [b * nx,     d + b * ny,   b * nz,       -b * d0],
        [c * nx,      c * ny,     d + c * nz,    -c * d0],
        [nx,          ny,           nz,           -d1]
    ])

    return matrix, d0, d1, d



# Function: project_points
# Purpose: Apply projection matrix to homogeneous points, perform perspective divide
# Transformed = M * points; x' = x/w, y'=y/w, z'=z/w
def project_points(matrix, points):
 
    transformed = np.matmul(matrix, points)  # Matrix multiply

    result = []

    for j in range(transformed.shape[1]):
        w = transformed[3, j]  # Homogeneous coordinate

        # Perspective divide
        x = transformed[0, j] / w
        y = transformed[1, j] / w
        z = transformed[2, j] / w

        result.append([x, y, z])

    return np.array(result)



# Function: find_vanishing_points
# Purpose: Compute vanishing points for each axis based on projection parameters
# Vanishing points occur where parallel lines intersect; depends on normal and camera position
def find_vanishing_points(normal, camera, d):
 
    nx, ny, nz = normal
    a, b, c = camera

    points = {}

    # Compute vanishing points if normal component is non-zero
    if nx != 0:
        points["VP1 (x-axis)"] = (
            round(a + d / nx, 3),
            round(b, 3),
            round(c, 3)
        )

    if ny != 0:
        points["VP2 (y-axis)"] = (
            round(a, 3),
            round(b + d / ny, 3),
            round(c, 3)
        )

    if nz != 0:
        points["VP3 (z-axis)"] = (
            round(a, 3),
            round(b, 3),
            round(c + d / nz, 3)
        )

    return points



# Function: convert_to_pixels
# Purpose: Map normalized projection coordinates to screen pixel coordinates
# Performs scaling and translation to fit canvas with borders, maintains aspect ratio
def convert_to_pixels(points):
 
    x_values = points[:, 0]
    y_values = points[:, 1]

    # Find bounding box
    xmin = np.min(x_values)
    xmax = np.max(x_values)

    ymin = np.min(y_values)
    ymax = np.max(y_values)

    width_range = xmax - xmin
    height_range = ymax - ymin

    # Avoid division by zero
    if width_range == 0:
        width_range = 1

    if height_range == 0:
        height_range = 1

    # Compute scaling factors
    sx = (WIDTH - 2 * BORDER) / width_range
    sy = (HEIGHT - 2 * BORDER) / height_range

    # Use uniform scale to maintain aspect ratio
    scale = min(sx, sy)

    # Compute center
    center_x = (xmin + xmax) / 2
    center_y = (ymin + ymax) / 2

    pixels = []

    for point in points:

        x = point[0]
        y = point[1]

        # Transform to screen coordinates (invert y for typical display)
        screen_x = int(
            WIDTH / 2 + (x - center_x) * scale
        )

        screen_y = int(
            HEIGHT / 2 - (y - center_y) * scale
        )

        pixels.append((screen_x, screen_y))

    return pixels



# Function: visible_face
# Purpose: Back-face culling - determine if face is visible from camera
# Face visible if normal points towards camera (dot product > 0)
def visible_face(normal, face_point, camera):
 
    # Vector from face point to camera
    direction = camera - face_point

    # Dot product to check visibility
    value = np.dot(normal, direction)

    return value > 0



# Function: draw_cube
# Purpose: Draw visible edges of cube on canvas
def draw_cube(image, pixel_points, camera):
 
    for vertex_list, normal, face_point in cube_faces:

        # Perform back-face culling
        if not visible_face(normal, face_point, camera):
            continue

        # Draw 4 edges of the face
        for i in range(4):

            first = vertex_list[i]
            second = vertex_list[(i + 1) % 4]

            p1 = pixel_points[first]
            p2 = pixel_points[second]

            # Draw line
            cv2.line(
                image,
                p1,
                p2,
                (0, 0, 0),      # Black color
                1,              # Line thickness
                cv2.LINE_AA     # Anti-aliasing
            )



# Process each case
for item in cases:
 
    R = item["R"]  # Reference
    N = item["N"]  # Normal
    C = item["C"]  # Camera position

    # Compute projection
    P, d0, d1, d = perspective_matrix(N, R, C)

    # Project cube vertices
    projected = project_points(P, vertices)

    print("\n" + item["title"])

    # Display projected coordinates
    for index, point in enumerate(projected):
 
        print(
            f"  {names[index]}' = "
            f"({point[0]:.3f}, "
            f"{point[1]:.3f}, "
            f"{point[2]:.3f})"
        )

    # Find and display vanishing points
    vanishing_points = find_vanishing_points(N, C, d)

    print("Vanishing Points:", vanishing_points)

    # Convert to pixels
    image_points = convert_to_pixels(projected)

    # Create canvas
    canvas = np.full(
        (HEIGHT, WIDTH, 3),
        255,  # White background
        dtype=np.uint8
    )

    # Draw cube
    draw_cube(
        canvas,
        image_points,
        C
    )

    # Display
    cv2.imshow(
        item["title"],
        canvas
    )

    # Move window to specific position
    if item["id"] in positions:
 
        x, y = positions[item["id"]]
 
        cv2.moveWindow(
            item["title"],
            x,
            y
        )

    # Save image
    cv2.imwrite(
        item["id"] + ".png",
        canvas
    )


# Wait for user input and close windows
cv2.waitKey(0)
cv2.destroyAllWindows()

