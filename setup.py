import os
from setuptools import setup, find_packages

# Path to the requirements file
requirements_path = os.path.join(os.path.dirname(__file__), "requirements.txt")


def _read_requirements(path: str) -> list[str]:
    """Parse a simple requirements.txt without relying on pkg_resources.

    pkg_resources (setuptools) is deprecated and may not be present in isolated
    build environments, which breaks editable installs under newer pip/setuptools.
    """
    if not os.path.exists(path):
        return []

    requirements: list[str] = []
    with open(path, "r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            # Drop inline comments: "package>=1.0  # comment"
            if " #" in line:
                line = line.split(" #", 1)[0].strip()
            requirements.append(line)

    return requirements


setup(
    name="diffsynth",
    version="1.1.3",
    description="Enjoy the magic of Diffusion models!",
    author="Artiprocher",
    packages=find_packages(),
    install_requires=_read_requirements(requirements_path),
    include_package_data=True,
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: Apache Software License",
        "Operating System :: OS Independent",
    ],
    package_data={"diffsynth": ["tokenizer_configs/**/**/*.*"]},
    python_requires=">=3.6",
)
