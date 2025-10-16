"""
Python script to visualize one PCD file or the difference between two PCD files with plotly.

Usage:
```bash
# Visualize a single PCD file
python visualize_pcd.py cloud.pcd
```

```bash
# Visualize the difference between two PCD files
python visualize_pcd.py cloud1.pcd cloud2.pcd
```
"""

import argparse
import open3d as o3d
import numpy as np
import plotly.graph_objects as go
import plotly.express as px


def visualize_single_pcd(
    pcd: o3d.geometry.PointCloud, title: str = "Point Cloud"
) -> None:
    points = np.asarray(pcd.points)
    fig = go.Figure(
        data=[
            go.Scatter3d(
                x=points[:, 0],
                y=points[:, 1],
                z=points[:, 2],
                mode="markers",
                marker=dict(size=2, opacity=0.8),
                name=title,
            )
        ]
    )
    fig.update_layout(
        title=title,
        scene=dict(xaxis_title="X", yaxis_title="Y", zaxis_title="Z", aspectmode="data"),
    )
    fig.show()


def visualize_pcd_difference(
    pcd1: o3d.geometry.PointCloud,
    pcd2: o3d.geometry.PointCloud,
    name1: str = "Cloud 1",
    name2: str = "Cloud 2",
) -> None:
    points1 = np.asarray(pcd1.points)
    points2 = np.asarray(pcd2.points)
    fig = go.Figure()
    # First point cloud
    fig.add_trace(
        go.Scatter3d(
            x=points1[:, 0],
            y=points1[:, 1],
            z=points1[:, 2],
            mode="markers",
            marker=dict(size=2, color="blue", opacity=0.6),
            name=name1,
        )
    )
    # Second point cloud
    fig.add_trace(
        go.Scatter3d(
            x=points2[:, 0],
            y=points2[:, 1],
            z=points2[:, 2],
            mode="markers",
            marker=dict(size=2, color="red", opacity=0.6),
            name=name2,
        )
    )
    fig.update_layout(
        title=f"Comparison: {name1} vs {name2}",
        scene=dict(xaxis_title="X", yaxis_title="Y", zaxis_title="Z", aspectmode="data"),
    )
    fig.show()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pcd_files", nargs="+", help="One or two PCD files to visualize")
    args = parser.parse_args()

    if len(args.pcd_files) == 1:
        pcd = o3d.io.read_point_cloud(args.pcd_files[0])
        visualize_single_pcd(pcd, f"Point Cloud: {args.pcd_files[0]}")
    elif len(args.pcd_files) == 2:
        pcd1 = o3d.io.read_point_cloud(args.pcd_files[0])
        pcd2 = o3d.io.read_point_cloud(args.pcd_files[1])
        visualize_pcd_difference(pcd1, pcd2, args.pcd_files[0], args.pcd_files[1])
    else:
        print("Error: Please provide 1 or 2 PCD files")
        parser.print_help()
