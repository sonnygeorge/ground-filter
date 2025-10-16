"""
Python script to plot the distribution of phi (polar/elevation) angles of PCD points from
a hypothetical sensor z-coordinate.

Premise:
- For a LiDAR sensor that produces points in latitudinal bands/rings at various phi-angles,
  its true z-coordinate will produce a histogram with unambiguous peaks at only those angles.
  In contrast, an incorrectly guessed z-coordinate will not "see" the PCD points in unambiuous
  bands, resulting in a more diffuse histogram.

Assumes:
1. Sensor is at x=0, y=0
2. Sensor produces points in latitudinal bands/rings at varying elevations (phi angles)

Example (plots angle from a theoretical sensor at x=0, y=0, z=0):
```bash
python plot_phis_from_z.py --pcd-file cloud.pcd --from-z 0.0
```
"""

import argparse
import open3d as o3d
import numpy as np
import matplotlib.pyplot as plt


def plot_phis_from_sensor_z(pcd: o3d.geometry.PointCloud, from_z: float = 0.0) -> None:
    candidate_pos = np.array([0, 0, from_z])  # Assume sensor at x=0, y=0
    relative_points = np.asarray(pcd.points) - candidate_pos
    r = np.linalg.norm(relative_points, axis=1)
    phi = np.arcsin(relative_points[:, 2] / r)
    plt.title(f"Phi-angle distribution from assumed sensor position: x=0.0, y=0.0, z={from_z}")
    plt.hist(phi, bins=300)
    plt.show()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pcd-file", type=str, required=True)
    parser.add_argument("--from-z", type=float, default=0.0)
    args = parser.parse_args()

    pcd = o3d.io.read_point_cloud(args.pcd_file)  # Load point cloud
    plot_phis_from_sensor_z(pcd, args.from_z)  # Plot phi distribution
