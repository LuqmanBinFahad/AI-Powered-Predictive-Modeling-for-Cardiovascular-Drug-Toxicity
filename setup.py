from setuptools import setup, find_packages

setup(
    name="cardiotox-predictor",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        'pandas',
        'numpy',
        'scikit-learn',
        'torch',
        'tensorflow',
        'rdkit',
        'deepchem',
        'matplotlib',
        'seaborn',
    ],
    author="Your Name",
    author_email="your.email@example.com",
    description="AI-Powered Predictive Modeling for Cardiovascular Drug Toxicity",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/cardiotox-predictor",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.8',
)
