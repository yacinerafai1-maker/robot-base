import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Bool

class RobotNode(Node):
    def __init__(self):
        super().__init__('robot_node')
        self.robot_name = self.get_namespace()
        
        # Publishers
        self.heartbeat_pub = self.create_publisher(Bool, 'heartbeat', 10)
        self.status_pub = self.create_publisher(String, 'status', 10)
        
        # Timer heartbeat toutes les secondes
        self.create_timer(1.0, self.send_heartbeat)
        
        self.get_logger().info(f'Robot démarré : {self.robot_name}')

    def send_heartbeat(self):
        msg = Bool()
        msg.data = True
        self.heartbeat_pub.publish(msg)
        self.get_logger().info(f'{self.robot_name} — heartbeat ✅')

def main(args=None):
    rclpy.init(args=args)
    node = RobotNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
