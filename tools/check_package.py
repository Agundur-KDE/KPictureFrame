#!/usr/bin/env python3
"""Validate the plasma applet's packaged data and QML syntax without a GUI."""

import json
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET


def main():
    package = Path(__file__).resolve().parents[1] / "package"
    metadata = json.loads((package / "metadata.json").read_text())
    if metadata["KPackageStructure"] != "Plasma/Applet" or metadata["KPlugin"]["Id"] != "de.agundur.kpictureframe":
        raise ValueError("Invalid KPictureFrame applet metadata")

    config = ET.parse(package / "contents/config/main.xml")
    image = config.findtext(".//{*}entry[@name='imagePath']/{*}default")
    if not image or not (package / "contents/ui" / image).is_file():
        raise ValueError("The default picture is missing from the package")

    qml_files = sorted((package / "contents").rglob("*.qml"))
    if not qml_files:
        raise ValueError("The package contains no QML files")
    for qml_file in qml_files:
        subprocess.run([sys.argv[1], str(qml_file)], stdout=subprocess.DEVNULL, check=True)
    print(f"Validated applet metadata, configuration, default image and {len(qml_files)} QML files.")


if __name__ == "__main__":
    main()
