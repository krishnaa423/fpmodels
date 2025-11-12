#region modules
from setuptools import setup, find_packages
#endregion

#region variables
#endregion

#region functions
setup(
    name='fpmodels',
    version='0.1.0',
    description='First principles Models',
    long_description='First principles Models',
    author='Krishnaa Vadivel',
    author_email='krishnaa.vadivel@yale.edu',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    include_package_data=True,
    package_data={'fpmodels': ['data/**/*']},
    install_requires=[
        'numpy',
        'scipy',
        'matplotlib',
        # Make sure to install Julia with WannierIO package. 
    ],
    entry_points={
        'console_scripts': [
            'fpmodels=fpmodels.scripts.fpmodels:fpmodels',
        ],
    },
)
#endregion

#region classes
#endregion