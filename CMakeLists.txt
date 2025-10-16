cmake_minimum_required(VERSION 3.10)
project(GroundFilter)

# Set C++ standard
set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Find PCL
find_package(PCL REQUIRED)

# Include directories
include_directories(${PCL_INCLUDE_DIRS})

# Link directories
link_directories(${PCL_LIBRARY_DIRS})

# Add definitions
add_definitions(${PCL_DEFINITIONS})

# Add executable
add_executable(ground_filter src/main.cpp)

# Link libraries
target_link_libraries(ground_filter ${PCL_LIBRARIES})