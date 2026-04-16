from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith("#")]

setup(
    name = "Amine's Recommender LLMOps and AIOps Bootcamp",
    version ="0.1",
    author = "Siddhartha Roy",
    packages = find_packages(),
    install_requires = requirements,
)