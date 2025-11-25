# setup.py

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="fuzzyml",
    version="0.1.0",
    author="Mohammad Hossein Safarpour",
    author_email="safarpour.mh1@gmail.com",
    description="A modern Python library for fuzzy inference and interpretable prediction",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/safarpour-mh/fuzzyml",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.20.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "black",
            "flake8",
        ],
    },
    keywords="fuzzy, fuzzy-logic, ai, machine-learning, interpretable-ai, prediction",
    project_urls={
        "Bug Reports": "https://github.com/safarpour-mh/fuzzyml/issues",
        "Source": "https://github.com/safarpour-mh/fuzzyml",
    },
)