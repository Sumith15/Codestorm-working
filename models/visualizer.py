import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np

class BinVisualizer:
    def __init__(self, bin_dims):
        self.bin_dims = bin_dims
        self.fig = plt.figure(figsize=(10, 8))
        self.ax = self.fig.add_subplot(111, projection='3d')
        
    def _draw_cube(self, x, y, z, dx, dy, dz, color='cyan', alpha=0.3):
        # Define the 8 vertices of a box
        xx = [x, x, x+dx, x+dx, x, x, x+dx, x+dx]
        yy = [y, y+dy, y+dy, y, y, y+dy, y+dy, y]
        zz = [z, z, z, z, z+dz, z+dz, z+dz, z+dz]
        
        # Define the 6 faces of the box
        vertices = [
            [(xx[0], yy[0], zz[0]), (xx[1], yy[1], zz[1]), (xx[2], yy[2], zz[2]), (xx[3], yy[3], zz[3])], # Bottom
            [(xx[4], yy[4], zz[4]), (xx[5], yy[5], zz[5]), (xx[6], yy[6], zz[6]), (xx[7], yy[7], zz[7])], # Top
            [(xx[0], yy[0], zz[0]), (xx[1], yy[1], zz[1]), (xx[5], yy[5], zz[5]), (xx[4], yy[4], zz[4])], # Side 1
            [(xx[2], yy[2], zz[2]), (xx[3], yy[3], zz[3]), (xx[7], yy[7], zz[7]), (xx[6], yy[6], zz[6])], # Side 2
            [(xx[1], yy[1], zz[1]), (xx[2], yy[2], zz[2]), (xx[6], yy[6], zz[6]), (xx[5], yy[5], zz[5])], # Side 3
            [(xx[4], yy[7], zz[7]), (xx[7], yy[3], zz[3]), (xx[3], yy[0], zz[0]), (xx[0], yy[4], zz[4])]  # Side 4
        ]
        
        poly = Poly3DCollection(vertices, facecolors=color, linewidths=1, edgecolors='black', alpha=alpha)
        self.ax.add_collection3d(poly)

    def render(self, packed_plan):
        # Set limits based on bin size
        self.ax.set_xlim([0, self.bin_dims[0]])
        self.ax.set_ylim([0, self.bin_dims[1]])
        self.ax.set_zlim([0, self.bin_dims[2]])
        
        self.ax.set_xlabel('Width')
        self.ax.set_ylabel('Height')
        self.ax.set_zlabel('Depth')
        self.ax.set_title('VisionStack 3D Packing Plan')

        # Draw each packed box
        for item in packed_plan:
            x, y, z = item['pos']
            w, h, d = item['dims']
            # Random color for each box to make them distinguishable
            color = np.random.rand(3,)
            self._draw_cube(x, y, z, w, h, d, color=color)
            
            # Label the box name
            self.ax.text(x + w/2, y + h/2, z + d/2, item['name'], color='black', fontweight='bold')

        plt.show()