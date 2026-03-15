from setuptools import setup, find_packages

setup(
    name="phys_vec",
    version="0.1.0",
    author="Lee Suho",
    author_email="safarovjavlonbek74@gmail.com",
    description="2D/3D vector library with physics and math_lib integration",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/SuhoPro777/phys_vec.get@master",
    packages=find_packages(),
    install_requires=[
        "math_lib"
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.8',
)