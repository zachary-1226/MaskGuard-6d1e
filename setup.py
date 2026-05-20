from setuptools import setup, find_packages

setup(
    name="MaskGuard",
    version="1.0.0",
    author="Zachary",
    description="A local face mask checker system based on Django.",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "Django==4.0.3",
        "Pillow",
        "aiohttp",
        "opencv-python",
        "imutils",
        "numpy",
        "tensorflow",
        "python-decouple",
    ],
)
