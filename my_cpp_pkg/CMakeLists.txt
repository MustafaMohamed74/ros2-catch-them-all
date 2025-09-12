cmake_minimum_required(VERSION 3.8)
project(my_cpp_pkg)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(example_interfaces REQUIRED)

add_executable(cpp_node src/my_first_cpp_node.cpp)
ament_target_dependencies(cpp_node rclcpp)

add_executable(robot_news_cpp src/robot_news_cpp_publisher.cpp)
ament_target_dependencies(robot_news_cpp rclcpp example_interfaces)

add_executable(news_monitor_cpp src/news_monitor_cpp_supscriber.cpp)
ament_target_dependencies(news_monitor_cpp rclcpp example_interfaces)

install(TARGETS
  cpp_node 
  robot_news_cpp
  news_monitor_cpp
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
