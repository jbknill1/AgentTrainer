from setuptools import setup, find_packages

setup(
    name="AgentTrainer",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "numpy",
        "gymnasium",
        "torch",
        "matplotlib"
    ],
    python_requires=">=3.11",
)
