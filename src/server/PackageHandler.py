from typing import Any

class PackageHandler:

    def __init__(self):
        pass

    def handle_package(self, pkg: dict[str, Any]) -> dict[str, Any] | None:

        self.PACKAGE_IDS[pkg.get("ID", "0")]

    def get_frame(self):
        pass

    PACKAGE_IDS: dict[str, Any] = {
        "0": lambda : None
    }

package_handler = PackageHandler()