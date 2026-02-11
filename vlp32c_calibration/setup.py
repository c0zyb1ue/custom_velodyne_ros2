from setuptools import setup
import os
from glob import glob

package_name = 'vlp32c_calibration'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),

        # Install launch files
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),

        # Install config files
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='rvi',
    maintainer_email='rvi@todo.todo',
    description='Extrinsic TF calibration utilities for VLP-32C',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'extrinsic_tf_broadcaster = vlp32c_calibration.extrinsic_tf_broadcaster:main',
        ],
    },
)
