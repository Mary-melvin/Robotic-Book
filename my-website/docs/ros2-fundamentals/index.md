---
title: ROS 2 Fundamentals
sidebar_label: ROS 2 Fundamentals
slug: /ros2-fundamentals
---

# ROS 2 Fundamentals

## Learning Objectives

- Understand the core concepts of Robot Operating System 2 (ROS 2)
- Identify the key differences between ROS 1 and ROS 2
- Recognize the main components of the ROS 2 architecture
- Learn how to create and manage ROS 2 packages
- Appreciate the role of ROS 2 in robotics development

## Introduction

ROS 2 (Robot Operating System 2) is the next-generation robotics framework that addresses the limitations of the original ROS while maintaining its core design philosophy of code reusability and modular architecture. Unlike its predecessor, ROS 2 is built on DDS (Data Distribution Service) for communication, making it suitable for industrial and commercial applications requiring greater security, reliability, and real-time capabilities.

ROS 2 provides a collection of tools, libraries, and conventions that aim to simplify the task of creating complex and robust robot behavior across a wide variety of robotic platforms. It supports multiple programming languages, provides tools for debugging and visualization, and enables distributed computing across multiple machines.

## Key Concepts

- **DDS (Data Distribution Service)**: The underlying middleware that provides reliable, real-time, scalable communication
- **Nodes**: Individual processes that perform computation and communicate with other nodes
- **Topics**: Named buses over which nodes exchange messages
- **Services**: Synchronous request/response communication between nodes
- **Actions**: Asynchronous communication pattern for long-running tasks with feedback
- **Packages**: Organizational units containing related functionality, including libraries, executables, configuration files, and documentation
- **Launch Files**: XML or Python files that start multiple nodes and configure parameters at once
- **Parameters**: Configuration values that can be changed at runtime
- **Interfaces**: Definitions of messages, services, and actions that enable communication
- **Workspaces**: Hierarchical file system structure for organizing packages

## Practical Example

Consider a simple robot with a camera and a motor controller. In ROS 2, you might have a camera node that publishes images to a topic called `/camera/image_raw`, and a perception node that subscribes to this topic to process the images. The perception node might then publish velocity commands to a topic called `/cmd_vel` that the motor controller node subscribes to.

Here's a basic example of how this might work in code:

```python
# Publisher node example
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image

class CameraNode(Node):
    def __init__(self):
        super().__init__('camera_node')
        self.publisher = self.create_publisher(Image, '/camera/image_raw', 10)
        timer_period = 0.1  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        msg = Image()
        # Fill in image data
        self.publisher.publish(msg)
        self.get_logger().info('Publishing image')

def main(args=None):
    rclpy.init(args=args)
    camera_node = CameraNode()
    rclpy.spin(camera_node)
    camera_node.destroy_node()
    rclpy.shutdown()
```

## Summary

ROS 2 represents a significant advancement in robotics middleware, providing improved security, reliability, and real-time capabilities over ROS 1. Its architecture based on DDS enables robust communication in distributed systems, making it suitable for both research and commercial applications. Understanding ROS 2 fundamentals is essential for anyone working in modern robotics development.

## Further Reading

- ROS 2 Documentation: https://docs.ros.org/en/rolling/
- Quigley, M., Gerkey, B., & Smart, W. D. (2015). Programming Robots with ROS: A Practical Introduction to the Robot Operating System.
- Faconti, P. (2019). ROS Robot Programming: A Practical Introduction to the Robot Operating System.
- DDS specification and documentation for deeper understanding of the underlying middleware.