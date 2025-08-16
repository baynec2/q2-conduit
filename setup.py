from configparser import ConfigParser
from pathlib import Path
from setuptools import setup, find_packages
import versioneer

# Read metadata without importing q2_conduit
cfg = ConfigParser()
cfg.read(Path("q2_conduit") / "package_meta.ini")
META = cfg["meta"]


DIST_NAME = META["project_name"]      # e.g. "q2-conduit"
PKG_NAME = META["package_name"]      # e.g. "q2_conduit"

setup(
    name=DIST_NAME,
    version=versioneer.get_version(),
    cmdclass=versioneer.get_cmdclass(),
    packages=find_packages(),
    include_package_data=True,
    package_data={
        PKG_NAME: [
            META["citations_fname"],
            "package_meta.ini",
        ]
    },
    author=META["author"],
    author_email=META["email"],
    description=META["description"],
    license=META["license"],
    url=META["url"],
    entry_points={
        "qiime2.plugins": [
            f'{DIST_NAME}={PKG_NAME}.plugin_setup:plugin'
        ]
    },
)
