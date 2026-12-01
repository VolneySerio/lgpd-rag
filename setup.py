from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="LGPD-RAG",
    version="0.1",
    author="Volney",
    description="RAG-based assistant for LGPD and data protection best practices",
    packages=find_packages(),
    install_requires=requirements,
)