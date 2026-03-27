#!/usr/bin/env python3
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ecommerce-monitor",
    version="1.0.0",
    author="Ecommerce Monitor Team",
    author_email="your-email@example.com",
    description="A professional e-commerce competitive monitoring tool",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/ecommerce-monitor",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.25.1",
        "beautifulsoup4>=4.9.3",
        "python-dateutil>=2.8.1",
    ],
    entry_points={
        "console_scripts": [
            "ecommerce-monitor=scripts.monitor:main",
        ],
    },
)