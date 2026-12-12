# Import math for trigonometric functions (pi, cos, sin, sqrt)
import math

# Input parameters for 3D rotation about arbitrary axis (Rodrigues' rotation formula)
P = (1.0, 2.0, 3.0)       # A point on the axis of rotation (arbitrary axis passes through P)
V = (4.0, 5.0, 6.0)        # Direction vector of axis of rotation (unit direction will be used)
theta = 45.0              # Rotation angle in degrees
Q = (7.0, 8.0, 9.0)        # Point to be rotated about axis (line) PV by angle theta


# Function: identity
# Purpose: Return 4x4 identity matrix for homogeneous coordinates
# Identity matrix I such that I * M = M * I = M
def identity():
    return [[1.0, 0.0, 0.0, 0.0],
            [0.0, 1.0, 0.0, 0.0],
            [0.0, 0.0, 1.0, 0.0],
            [0.0, 0.0, 0.0, 1.0]]


# Function: matrix_multiply
# Purpose: Multiply two 4x4 matrices A * B -> C
# Standard matrix multiplication: C[i][j] = sum_k A[i][k] * B[k][j]
def matrix_multiply(A, B):
    C = identity()  # Initialize result as identity
    for i in range(4):      # Rows of A
        for j in range(4):  # Columns of B
            s = 0.0
            for k in range(4):  # Sum over columns of A / rows of B
                s = s + A[i][k] * B[k][j]
            C[i][j] = s
    return C


# Function: transform
# Purpose: Apply 4x4 homogeneous transformation matrix to 3D point (x,y,z)
# Homogeneous form: [x,y,z,1]^T; result = M * v, return (nx,ny,nz)
def transform(M, point):
    x = point[0]
    y = point[1]
    z = point[2]
    # Compute transformed coordinates (ignore w component)
    nx = M[0][0] * x + M[0][1] * y + M[0][2] * z + M[0][3]
    ny = M[1][0] * x + M[1][1] * y + M[1][2] * z + M[1][3]
    nz = M[2][0] * x + M[2][1] * y + M[2][2] * z + M[2][3]
    return (nx, ny, nz)


# Function: translation
# Purpose: Create 4x4 translation matrix T(dx,dy,dz)
# Translates point by (dx,dy,dz): last column holds translation components
def translation(dx, dy, dz):
    T = identity()
    T[0][3] = dx  # Translation in x
    T[1][3] = dy  # Translation in y
    T[2][3] = dz  # Translation in z
    return T


# Function: rotation_x
# Purpose: Create 4x4 rotation matrix about X axis by angle with cos=c, sin=s
# Standard form for rotation about X
def rotation_x(c, s):                 
    R = identity()
    R[1][1] = c      # cos
    R[1][2] = -s     # -sin
    R[2][1] = s      # sin
    R[2][2] = c      # cos
    return R


# Function: rotation_y
# Purpose: Create 4x4 rotation matrix about Y axis by angle with cos=c, sin=s
def rotation_y(c, s):
    R = identity()
    R[0][0] = c      # cos
    R[0][2] = s      # sin (note different arrangement for Y)
    R[2][0] = -s     # -sin
    R[2][2] = c      # cos
    return R


# Function: rotation_z
# Purpose: Create 4x4 rotation matrix about Z axis by angle with cos=c, sin=s
def rotation_z(c, s):
    R = identity()
    R[0][0] = c      # cos
    R[0][1] = -s     # -sin
    R[1][0] = s      # sin
    R[1][1] = c      # cos
    return R


# Function: show
# Purpose: Display transformed point with label
def show(name, point):
    print(f"  {name:<26} {point[0]:8.4f}, {point[1]:8.4f}, {point[2]:8.4f}")


# Function: main
# Purpose: Rotate point Q about arbitrary axis defined by point P and direction V by angle theta
# Method (Rodrigues' rotation via axis alignment):
# 1. Translate so axis passes through origin: T(-P)
# 2. Align axis V with Z-axis using rotations about Y then X: A = R_y * R_x
# 3. Rotate by theta about Z: R_K = R_z(theta)
# 4. Undo alignment: A_inv = R_x^(-1)*R_y^(-1)
# 5. Translate back: T(P)
# Total transformation M = T(P) * A_inv * R_z(theta) * A * T(-P)
def main():
    a = V[0]
    b = V[1]
    c = V[2]
    # Convert angle from degrees to radians
    angle = theta * math.pi / 180.0

    # Compute normalization factors for axis alignment
    mod = math.sqrt(a * a + b * b + c * c)         # |V| - magnitude of axis vector
    lam = math.sqrt(b * b + c * c)                 # Projection magnitude in yz plane

    # Build transformation sequence
    T_neg_P = translation(-P[0], -P[1], -P[2])     # Step 1: Translate axis to origin
    # Step 2: Align axis V with positive Z axis
    # First rotate about Y to bring V into XZ plane, then about X to align with Z
    A = matrix_multiply(rotation_y(lam / mod, -a / mod),
                        rotation_x(c / lam, b / lam))
    # Step 3: Rotate by theta about Z axis (aligned)
    R_K = rotation_z(math.cos(angle), math.sin(angle))
    # Step 4: Undo alignment (inverse rotations)
    A_inv = matrix_multiply(rotation_x(c / lam, -b / lam),
                            rotation_y(lam / mod, a / mod))
    # Step 5: Translate back
    T_pos_P = translation(P[0], P[1], P[2])

    print("")
    print(f"  P = {P} , V = {V} , theta = {theta} degrees")
    print("")

    # Apply transformations sequentially
    q = Q
    show("start", q)                      # Original point

    q = transform(T_neg_P, q)
    show("translate P to origin", q)      # Axis at origin

    q = transform(A, q)
    show("align V with K", q)            # Axis aligned with Z

    q = transform(R_K, q)
    show("rotate theta about K", q)      # Rotation about aligned axis

    q = transform(A_inv, q)
    show("undo the alignment", q)        # Restore original orientation

    q = transform(T_pos_P, q)
    show("translate back", q)            # Restore position

    print("")


# Entry point
if __name__ == "__main__":
    main()

