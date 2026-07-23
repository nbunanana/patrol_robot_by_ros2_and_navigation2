from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult
import rclpy
from rclpy.duration import Duration


def set_pose(goal_pose: PoseStamped, nav: BasicNavigator, frame_id: str, stamp,x: float, y: float, w: float) -> PoseStamped:
    goal_pose.header.frame_id = frame_id
    goal_pose.header.stamp = stamp
    goal_pose.pose.position.x = x
    goal_pose.pose.position.y = y
    goal_pose.pose.orientation.w = w
    return goal_pose

def main():
    rclpy.init()
    nav = BasicNavigator()

    nav.waitUntilNav2Active()

    goal_poses = []

    goal_pose1 = PoseStamped()
    goal_pose1 = set_pose(goal_pose1, nav, 'map', nav.get_clock().now().to_msg(), 0.0, 0.0, 1.0)
    goal_poses.append(goal_pose1)


    goal_pose2 = PoseStamped()
    goal_pose2 = set_pose(goal_pose2, nav, 'map', nav.get_clock().now().to_msg(), 2.0, 0.0, 1.0)
    goal_poses.append(goal_pose2)


    goal_pose3 = PoseStamped()
    goal_pose3 = set_pose(goal_pose3, nav, 'map', nav.get_clock().now().to_msg(), 2.0, 2.0, 1.0)
    goal_poses.append(goal_pose3)

    nav.followWaypoints(goal_poses)
    while not nav.isTaskComplete():
        feedback = nav.getFeedback()
        nav.get_logger().info(f"路点编号：{feedback.current_waypoint}")
        # 超时自动取消
        if Duration.from_msg(feedback.navigation_time) > Duration(seconds=600.0):
            nav.cancelTask()

    result = nav.getResult()
    if result == TaskResult.SUCCEEDED:
        nav.get_logger().info('导航结果：成功')
    elif result == TaskResult.CANCELED:
        nav.get_logger().warn('导航结果：被取消')
    elif result == TaskResult.FAILED:
        nav.get_logger().error('导航结果：失败')
    else:
        nav.get_logger().error('导航结果：返回状态无效')



if __name__ == "__main__":
    main()