from setuptools import setup

setup(
    name='data-sweeper',
    version='0.1.0',
    py_modules=['data_sweeper'],
    install_requires=[
        'pandas>=2.0.0',
        'rich>=13.0.0',
        'openpyxl>=3.1.0'
    ],
    entry_points={
        'console_scripts': [
            'data-sweeper=data_sweeper:main',
        ],
    },
)
