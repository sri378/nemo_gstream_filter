from setuptools import find_packages, setup

package_name = 'nemo_gstream_filter'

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
    maintainer='Srinidhi',
    maintainer_email='srinidhi1.dwarak@gmail.com',
    description='GStreamer wrapper with UI filter controls for AUV pipeline inspection',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'transmitter = nemo_gstream_filter.transmitter:main',
            'receiver = nemo_gstream_filter.receiver:main',
        ],
    },
)
