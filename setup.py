from setuptools import setup, find_packages

with open("README.md", encoding="utf-8") as file:
    long_description = file.read()

setup(
    name="hesam-pass-generator",
    version="0.1.0",
    description="A simple Python package for calculating averages",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Hesam Alvandi",
    packages=find_packages(),
    python_requires=">=3.10",
)