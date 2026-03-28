from setuptools import find_packages, setup

package_name = 'ros2_fundamentals_examples'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='gauravgupta',
    maintainer_email='gauravgupta221023@gmail.com',
    description='Basic ROS 2 Python publisher and subscriber examples',
    license='Apache-2.0',
    extras_require={
        'test': ['pytest'],
    },
    entry_points={
        'console_scripts': [
            'py_minimal_publisher = ros2_fundamentals_examples.py_minimal_publisher:main',
            'py_minimal_subscriber = ros2_fundamentals_examples.py_minimal_subscriber:main',
        ],
    },
)