from pathlib import Path

import shutil
import sys
import json

import os
import sys


script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(script_dir)

from configure import configure_ocr_model

working_dir = Path(__file__).parent.parent
install_path = working_dir / Path("install")

args = sys.argv[1:]
resource_only = "--resource-only" in args
positional_args = [a for a in args if a != "--resource-only"]
version = positional_args[0] if positional_args else "v0.0.1"


def install_deps():
    shutil.copytree(
        working_dir / "deps" / "bin",
        install_path,
        ignore=shutil.ignore_patterns(
            "*MaaDbgControlUnit*",
            "*MaaThriftControlUnit*",
            "*MaaWin32ControlUnit*",
            "*MaaRpc*",
            "*MaaHttp*",
        ),
        dirs_exist_ok=True,
    )
    shutil.copytree(
        working_dir / "deps" / "share" / "MaaAgentBinary",
        install_path / "MaaAgentBinary",
        dirs_exist_ok=True,
    )


def install_resource():

    configure_ocr_model()

    install_path.mkdir(parents=True, exist_ok=True)
    shutil.copytree(
        working_dir / "assets" / "resource",
        install_path / "resource",
        dirs_exist_ok=True,
    )
    locales_dir = working_dir / "assets" / "locales"
    if locales_dir.is_dir():
        shutil.copytree(
            locales_dir,
            install_path / "locales",
            dirs_exist_ok=True,
        )
    shutil.copy2(
        working_dir / "assets" / "interface.json",
        install_path,
    )

    with open(install_path / "interface.json", "r", encoding="utf-8") as f:
        interface = json.load(f)

    interface["version"] = version

    with open(install_path / "interface.json", "w", encoding="utf-8") as f:
        json.dump(interface, f, ensure_ascii=False, indent=4)


def install_chores():
    install_path.mkdir(parents=True, exist_ok=True)
    for file in ["README.md", "LICENSE"]:
        shutil.copy2(
            working_dir / file,
            install_path,
        )
    # shutil.copytree(
    #     working_dir / "docs",
    #     install_path / "docs",
    #     dirs_exist_ok=True,
    #     ignore=shutil.ignore_patterns("*.yaml"),
    # )


def install_agent():
    shutil.copytree(
        working_dir / "agent",
        install_path / "agent",
        dirs_exist_ok=True,
    )

    with open(install_path / "interface.json", "r", encoding="utf-8") as f:
        interface = json.load(f)

    if sys.platform.startswith("win"):
        interface["agent"]["child_exec"] = r"{PROJECT_DIR}/python/python.exe"
    elif sys.platform.startswith("darwin"):
        interface["agent"]["child_exec"] = r"{PROJECT_DIR}/python/bin/python3"
    elif sys.platform.startswith("linux"):
        interface["agent"]["child_exec"] = r"python3"

    interface["agent"]["child_args"] = ["-u", r"{PROJECT_DIR}/agent/main.py"]

    with open(install_path / "interface.json", "w", encoding="utf-8") as f:
        json.dump(interface, f, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    if not resource_only:
        install_deps()
    install_resource()
    install_chores()
    # install_agent()

    print(f"Install to {install_path} successfully.")
