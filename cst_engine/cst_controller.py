import logging
import os
from pathlib import Path

logger = logging.getLogger("UAD.CST.Controller")


class CSTController:
    def __init__(self, connection):

        self.connection = connection
        self.resource_root = os.environ.get("UAD_RESOURCE_DIR")
        self.resource_source = os.environ.get("UAD_RESOURCE_SOURCE")

        self.project = None

        self.project_path = None

    # --------------------------------
    # CHECK CONNECTION
    # --------------------------------

    def require_connection(self):

        if not self.connection.connected:
            raise RuntimeError("CST is not connected.")

        return self.connection.design_environment

    # --------------------------------
    # CREATE NEW MWS PROJECT
    # --------------------------------

    def new_project(self, project_path):

        env = self.require_connection()

        path = Path(project_path)

        if path.suffix.lower() != ".cst":
            path = path.with_suffix(".cst")

        path.parent.mkdir(parents=True, exist_ok=True)

        if path.exists():
            raise FileExistsError("Project already exists: {}".format(path))

        project = env.new_mws()

        self.project = project

        self.project_path = path

        if hasattr(project, "activate"):
            project.activate()

        self.save_project()

        logger.info("New MWS project: %s", path)

        return path

    # --------------------------------
    # OPEN PROJECT
    # --------------------------------

    def open_project(self, project_path):

        env = self.require_connection()

        path = Path(project_path)

        if not path.is_file():
            raise FileNotFoundError(str(path))

        project = env.open_project(str(path))

        self.project = project

        self.project_path = path

        if hasattr(project, "activate"):
            project.activate()

        logger.info("Opened project: %s", path)

        return path

    # --------------------------------
    # SAVE PROJECT
    # --------------------------------

    def save_project(self):

        if self.project is None:
            raise RuntimeError("No CST project is active.")

        if self.project_path is None:
            raise RuntimeError("Project path is not defined.")

        if self.project.save(str(self.project_path), allow_overwrite=True) is False:
            raise RuntimeError("CST project save failed")

        logger.info("Project saved: %s", self.project_path)

        return self.project_path

    # --------------------------------
    # SAVE AS
    # --------------------------------

    def save_as(self, new_path):

        if self.project is None:
            raise RuntimeError("No active project.")

        path = Path(new_path)

        if path.suffix.lower() != ".cst":
            path = path.with_suffix(".cst")

        path.parent.mkdir(parents=True, exist_ok=True)

        if path.exists():
            raise FileExistsError("Destination already exists: {}".format(path))

        self.project.save(str(path), allow_overwrite=False)

        self.project_path = path

        logger.info("Project saved as: %s", path)

        return path

    # --------------------------------
    # EXECUTE VBA THROUGH HISTORY
    # --------------------------------

    def execute_vba(self, title, vba_code):

        if self.project is None:
            raise RuntimeError("No active CST project.")

        model3d = getattr(self.project, "model3d", None)
        if model3d is None:
            model3d = getattr(self.project, "modeler", None)

        if model3d is None:
            raise RuntimeError("CST model3d interface unavailable.")

        if not hasattr(model3d, "add_to_history"):
            raise RuntimeError("add_to_history() is unavailable.")

        if model3d.add_to_history(str(title), str(vba_code)) is False:
            raise RuntimeError("CST rejected " + str(title))

        logger.info("VBA command submitted: %s", title)

        return True

    # --------------------------------
    # CLOSE PROJECT REFERENCE
    # --------------------------------

    def close_project(self, save=True):

        if self.project is None:
            return

        if save:
            self.save_project()

        project = self.project

        if not callable(getattr(project, "close", None)) or project.close() is False:
            raise RuntimeError("CST refused to close the active project.")

        self.project = None

        self.project_path = None

        logger.info("Project closed.")
