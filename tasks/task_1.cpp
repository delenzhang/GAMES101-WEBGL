#include <iostream>
#include <cmath>
#include <Eigen/Core>
#include <Eigen/Dense>

using namespace std;
using namespace Eigen;


// Eigen::Vector3d rotation_fun(double deg) {
//     double angle = deg * M_PI / 180.0;
    
// }


int main() {
    // 1. 定义点 P = (2, 1) 的齐次坐标 (2, 1, 1)
    Eigen::Vector3d p(2.0, 1.0, 1.0);

    // 2. 定义旋转矩阵 R (逆时针旋转 45度)
    double angle = 45.0 * M_PI / 180.0; // 弧度制
    Eigen::Matrix3d rotation;
    rotation << std::cos(angle), -std::sin(angle), 0,
                std::sin(angle),  std::cos(angle), 0,
                0,                0,               1;

    // 3. 定义平移矩阵 T (平移 (1, 2))
    Eigen::Matrix3d translation;
    translation << 1, 0, 1,
                   0, 1, 2,
                   0, 0, 1;

    // 4. 计算变换后的点 P' = T * R * P
    // 注意：按照题目描述，先旋转再平移，矩阵乘法顺序为 T * (R * P)
    Eigen::Vector3d p_transformed = translation * rotation * p;

    printf("M_PI : {%f}\n", M_PI);

    // 5. 输出结果
    std::cout << "Original point P: (2, 1)" << std::endl;
    std::cout << "After rotating 45 degrees CCW and translating (1, 2):" << std::endl;
    std::cout << "Resulting coordinates: (" << p_transformed.x() << ", " << p_transformed.y() << ")" << std::endl;

    return 0;
}

