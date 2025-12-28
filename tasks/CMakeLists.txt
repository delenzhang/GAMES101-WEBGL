cmake_minimum_required(VERSION 3.10)
# 打开 compile_commands
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
project(TransformationDemo)

# 设置 C++ 标准
set(CMAKE_CXX_STANDARD 17)

# 寻找 Eigen3
find_package(Eigen3 REQUIRED)

# 寻找 OpenCV
find_package(OpenCV REQUIRED)

add_executable(task1 task_1.cpp)
target_link_libraries(task1 Eigen3::Eigen ${OpenCV_LIBS})



