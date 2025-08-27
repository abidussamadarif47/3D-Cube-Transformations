import numpy as np
import math
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

cube_vertices = np.array([
    [-1, -1, -1, 1],  # Vertex 0
    [1, -1, -1, 1],   # Vertex 1
    [1,  1, -1, 1],   # Vertex 2
    [-1, 1, -1, 1],   # Vertex 3
    [-1, -1,  1, 1],  # Vertex 4
    [1, -1,  1, 1],   # Vertex 5
    [1,  1,  1, 1],   # Vertex 6
    [-1, 1,  1, 1]    # Vertex 7
])

cube_faces = [
    [0, 1, 2, 3],  # Back face
    [4, 5, 6, 7],  # Front face
    [0, 1, 5, 4],  # Bottom face
    [2, 3, 7, 6],  # Top face
    [1, 2, 6, 5],  # Right face
    [0, 3, 7, 4]   # Left face
]

def translation_matrix(tx, ty, tz):
    return np.array([
        [1, 0, 0, tx],
        [0, 1, 0, ty],
        [0, 0, 1, tz],
        [0, 0, 0, 1]
    ])

def scaling_matrix(sx, sy, sz):
    return np.array([
        [sx, 0,  0,  0],
        [0, sy,  0,  0],
        [0,  0, sz,  0],
        [0,  0,  0,  1]
    ])

def rotation_x_matrix(angle_deg):
    rad = math.radians(angle_deg)
    return np.array([
        [1, 0, 0, 0],
        [0, math.cos(rad), -math.sin(rad), 0],
        [0, math.sin(rad),  math.cos(rad), 0],
        [0, 0, 0, 1]
    ])

def rotation_y_matrix(angle_deg):
    rad = math.radians(angle_deg)
    return np.array([
        [math.cos(rad), 0, math.sin(rad), 0],
        [0, 1, 0, 0],
        [-math.sin(rad), 0, math.cos(rad), 0],
        [0, 0, 0, 1]
    ])

def rotation_z_matrix(angle_deg):
    rad = math.radians(angle_deg)
    return np.array([
        [math.cos(rad), -math.sin(rad), 0, 0],
        [math.sin(rad),  math.cos(rad), 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])


def transform(vertices, matrix):
    return np.dot(vertices, matrix.T)


def draw_cube(ax, vertices, faces, color='cyan', alpha=0.25):
    for face in faces:
        square = [vertices[i][:3] for i in face]
        ax.add_collection3d(
            Poly3DCollection([square],
                             facecolors=color,
                             linewidths=1,
                             edgecolors='black',
                             alpha=alpha))


if __name__ == "__main__":
    
    T = translation_matrix(2, 1, 0)   
    R = rotation_y_matrix(45) @ rotation_x_matrix(30)  
    S = scaling_matrix(1.5, 1.5, 1.5) 

    order1 = T @ R @ S
    vertices_order1 = transform(cube_vertices, order1)

    order2 = S @ R @ T
    vertices_order2 = transform(cube_vertices, order2)

    
    fig = plt.figure(figsize=(15, 5))

    
    ax1 = fig.add_subplot(131, projection='3d')
    draw_cube(ax1, cube_vertices, cube_faces, color='cyan')
    ax1.set_title("Original Cube")
    ax1.set_xlim([-5, 5]); ax1.set_ylim([-5, 5]); ax1.set_zlim([-5, 5])

    
    ax2 = fig.add_subplot(132, projection='3d')
    draw_cube(ax2, vertices_order1, cube_faces, color='orange')
    ax2.set_title("Order 1: T @ R @ S")
    ax2.set_xlim([-5, 5]); ax2.set_ylim([-5, 5]); ax2.set_zlim([-5, 5])

    
    ax3 = fig.add_subplot(133, projection='3d')
    draw_cube(ax3, vertices_order2, cube_faces, color='green')
    ax3.set_title("Order 2: S @ R @ T")
    ax3.set_xlim([-5, 5]); ax3.set_ylim([-5, 5]); ax3.set_zlim([-5, 5])

    plt.show()
