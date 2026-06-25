from setuptools import setup, find_packages

setup(
    name="mltoolkit",
    version="1.0.0",
    author="Yasaswi",
    description="Machine Learning Utility Library",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "numpy",
        "scikit-learn",
        "matplotlib"
    ]
)