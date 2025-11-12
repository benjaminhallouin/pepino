"""
Setup configuration for CRA Generator.
"""

from setuptools import find_packages, setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="pepino",
    version="1.0.0",
    author="Benjamin Hallouin",
    author_email="",
    description="Générateur automatique de Comptes Rendus d'Activité en PDF",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/votre-username/cra-generator",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Office/Business",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.7",
    install_requires=[
        "reportlab>=4.0.0",
    ],
    entry_points={
        "console_scripts": [
            "pepino=main:main",
        ],
    },
)
