"""
Setup file for publishing Plague God to PyPI
"""

from setuptools import setup

with open("PLAGUE_GOD_README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="plague-god",
    version="1.0.0",
    author="Your Name",  # Replace with your name
    author_email="your.email@example.com",  # Replace with your email
    description="A story-driven terminal RPG of divine resurrection",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/plague-god",  # Replace with your repo
    py_modules=["plague_god"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Games/Entertainment :: Role-Playing",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
        "Environment :: Console",
    ],
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "plague-god=plague_god:main",
        ],
    },
    keywords="game rpg terminal cli text-adventure dungeon-crawler",
)
