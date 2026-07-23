import os
import launch
import launch_ros
from ament_index_python.packages import get_package_share_directory
from launch.launch_description_sources import PythonLaunchDescriptionSource

def generate_launch_description():
    # 获取与拼接默认路径
    # 获取install目录下的功能包的路径
    fishbot_navigation2_dir = get_package_share_directory(
        'fishbot_navigation2'
    )
    nav2_bringup_dir = get_package_share_directory('nav2_bringup')
    rviz_config_dir = os.path.join(
        nav2_bringup_dir, 'rviz', 'nav2_default_view.rviz'
    )

    # 创建launch配置
    # 是否使用仿真时间
    use_sim_time = launch.substitutions.LaunchConfiguration(
        'use_sim_time', default=True)
    # map路径
    map_yaml_path = launch.substitutions.LaunchConfiguration(
        'map', default=os.path.join(fishbot_navigation2_dir, 'maps', 'room.yaml')
    )
    # nav2参数文件路径
    nav2_params_path = launch.substitutions.LaunchConfiguration(
        'params_file', default=os.path.join(fishbot_navigation2_dir, 'config', 'nav2_params.yaml')
    )

    return launch.LaunchDescription([
        # 声明新的Launch参数
        launch.actions.DeclareLaunchArgument('use_sim_time', default_value=use_sim_time, 
                                             description="Use simulation(Gazebo) clock if true"),
        launch.actions.DeclareLaunchArgument('map', default_value=map_yaml_path,
                                             description="Full path to map file to load"),
        launch.actions.DeclareLaunchArgument('params_files', default_value=nav2_params_path,
                                             description="Full path to param file to load"),

        # 嵌套其他launch启动文件
        launch.actions.IncludeLaunchDescription(
            # 把其他launch文件加载成一个LaunchDescription对象以供使用
            PythonLaunchDescriptionSource(
                [nav2_bringup_dir, '/launch', '/bringup_launch.py']
            ),
            # 使用 launch 参数替换原有参数
            launch_arguments={
                'map': map_yaml_path,
                'use_sim_time': use_sim_time,
                'params_file': nav2_params_path,
            }.items()
        ),

        # 启动ros2节点
        launch_ros.actions.Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            arguments=['-d', rviz_config_dir],
            parameters=[{'use_sim_time': use_sim_time}],
            output='screen',
        ),                
        ])