#include <pcl/io/pcd_io.h>
#include <pcl/point_types.h>
#include <pcl/segmentation/sac_segmentation.h>
#include <pcl/filters/extract_indices.h>
#include <iostream>


// E.g., the max height of what would be a trivial bump for a robot's wheels to pass over
const double GROUND_DISTANCE_THRESHOLD_METERS = 0.02; // 2cm

pcl::PointCloud<pcl::PointXYZ>::Ptr removeGroundPoints(const pcl::PointCloud<pcl::PointXYZ>::Ptr& input_cloud) {
    // Create segmentation object for plane fitting
    pcl::SACSegmentation<pcl::PointXYZ> seg;
    pcl::PointIndices::Ptr inliers(new pcl::PointIndices);
    pcl::ModelCoefficients::Ptr coefficients(new pcl::ModelCoefficients);
    
    // Configure RANSAC for plane detection
    seg.setOptimizeCoefficients(true);
    seg.setModelType(pcl::SACMODEL_PLANE);
    seg.setMethodType(pcl::SAC_RANSAC);
    seg.setDistanceThreshold(GROUND_DISTANCE_THRESHOLD_METERS);
    seg.setInputCloud(input_cloud);
    
    // Segment the largest planar component (ground)
    seg.segment(*inliers, *coefficients);
    if (inliers->indices.size() == 0) {
        std::cerr << "Could not estimate a planar model for the given data." << std::endl;
        return input_cloud;
    }
    
    // Calculate average z-level of ground points
    double sum_z = 0.0;
    for (const auto& index : inliers->indices) {
        sum_z += input_cloud->points[index].z;
    }
    double average_ground_z = sum_z / inliers->indices.size();
    
    // Extract non-ground points
    pcl::ExtractIndices<pcl::PointXYZ> index_extractor;
    pcl::PointCloud<pcl::PointXYZ>::Ptr filtered_cloud(new pcl::PointCloud<pcl::PointXYZ>);
    index_extractor.setInputCloud(input_cloud);
    index_extractor.setIndices(inliers);
    index_extractor.setNegative(true);  // Extract everything except the ground plane
    index_extractor.filter(*filtered_cloud);
    
    std::cout << "Removed " << inliers->indices.size() << " ground points" << std::endl;
    std::cout << "Average ground z-level: " << average_ground_z << std::endl;
    std::cout << "Kept " << filtered_cloud->points.size() << " obstacle points" << std::endl;
    return filtered_cloud;
}

int main(int argc, char** argv) {
    if (argc != 3) {
        std::cout << "Usage: " << argv[0] << " <input.pcd> <output.pcd>" << std::endl;
        return -1;
    }
    
    // Load point cloud
    pcl::PointCloud<pcl::PointXYZ>::Ptr cloud(new pcl::PointCloud<pcl::PointXYZ>);
    if (pcl::io::loadPCDFile<pcl::PointXYZ>(argv[1], *cloud) == -1) {
        std::cerr << "Couldn't read file " << argv[1] << std::endl;
        return -1;
    }
    std::cout << "Loaded " << cloud->points.size() << " points from " << argv[1] << std::endl;
    
    // Remove ground points
    pcl::PointCloud<pcl::PointXYZ>::Ptr filtered = removeGroundPoints(cloud);
    
    // Save filtered cloud
    pcl::io::savePCDFileASCII(argv[2], *filtered);
    std::cout << "Saved filtered cloud to " << argv[2] << std::endl;
    return 0;
}