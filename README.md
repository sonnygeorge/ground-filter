# Ground Point Filter

A simple C++ application that removes ground points from point cloud data using PCL's RANSAC plane segmentation.

## Table of Contents

- [Overview](#overview)
- [Dependencies](#dependencies)
  - [Installing PCL](#installing-pcl)
- [Building](#building)
- [Usage](#usage)
- [Assumptions](#assumptions)

## Overview

This project uses the Point Cloud Library (PCL) to filter out ground points from point cloud data, keeping only points that should be considered obstacles for robot navigation.

## Dependencies

- PCL (Point Cloud Library)
- CMake (version 3.10 or higher)
- C++14 compatible compiler

### Installing PCL

**macOS (using Homebrew):**
```bash
brew install pcl
```

**Ubuntu/Debian:**
```bash
sudo apt-get install libpcl-dev
```

**Other systems:** See [PCL installation guide](https://pointclouds.org/downloads/)

## Building

```bash
mkdir build
cd build
cmake ..
make
```

## Usage

```bash
./ground_filter <input.pcd> <output.pcd>
```

Example:
```bash
cd ..  # Go back to the root directory
./build/ground_filter cloud.pcd filtered_cloud.pcd
```

## Assumptions

⚠️ Assumes "ground" to be a **single plane** (e.g., no ramps, multiple "tiers", or other deformities).

⚠️ Assumes the input `.pcd` files are at least in standard PCD format with `x`, `y`, and `z` fields (cartesian coordinates, in meters). Extra fields (such as intensity, color, etc.) are ignored—only the x, y, z coordinates are processed. If the required x, y, z fields are missing, the program will fail to load the file.

## Scripts

`./scripts/` contains Python scripts for plotting/visualization.

Install requirements:
```bash
pip install -r scripts/requirements.txt
```

Example usage:
```bash
# Plot histogram of phi angles from an assumed sensor z-coordinate
python scripts/plot_phis_from_z.py --pcd-file cloud.pcd --from-z 0.0

# Visualize the difference between two clouds:
python scripts/visualize_pcd.py cloud.pcd filtered_cloud.pcd
```
