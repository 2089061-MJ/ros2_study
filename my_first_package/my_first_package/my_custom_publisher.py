import rclpy as rp
from rclpy.node import Node
from geometry_msgs.msg import Twist

class TurtlesimPublisher(Node):
    def __init__(self):
        super().__init__('turtlesim_publisher')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.get_logger().info("Turtlesim keyboard control started (w/s/a/d to move, q to quit)")

    def run(self):
        linear_speed = 2.0
        angular_speed = 2.0

        try:
            while rp.ok():
                key = input("Enter command (w/s/a/d/q): ").strip().lower()
                msg = Twist()

                if key == 'w':
                    msg.linear.x = linear_speed
                elif key == 's':
                    msg.linear.x = -linear_speed
                elif key == 'a':
                    msg.angular.z = angular_speed
                elif key == 'd':
                    msg.angular.z = -angular_speed
                elif key == 'q':
                    print("Shutdown...")
                    break
                else:
                    print("Invalid key, stopping.")
                    msg.linear.x = 0.0
                    msg.angular.z = 0.0

                self.publisher.publish(msg)

        except KeyboardInterrupt:
            print("Interrupted by user")

def main(args=None):
    rp.init(args=args)
    node = TurtlesimPublisher()
    node.run()
    node.destroy_node()
    rp.shutdown()

if __name__ == '__main__':
    main()
