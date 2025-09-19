from setuptools import find_packages, setup

package_name = 'calculator'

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
    maintainer='Kauan',
    maintainer_email='kauan.machado@ufu.br',
    description='Pacote ROS2: Calculadora Cliente/Servidor',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'servidor = calculator.calculator_servidor:main',
            'cliente = calculator.calculator_cliente:main',
        ],
    },
)