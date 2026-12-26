"""Shared actions for the two-conductor antenna editors."""

from PySide6.QtWidgets import QComboBox, QDialog, QFileDialog, QMessageBox

from designs.design_manager import DesignManager


class ConductorDialog(QDialog):
    def schedule(self, *_):
        self.generate_btn.setEnabled(False)
        self.save_btn.setEnabled(False)
        self.timer.start(150)

    def record(self):
        params = {
            k: b.currentText() if isinstance(b, QComboBox) else b.value()
            for k, b in self.boxes.items()
        }
        return DesignManager.create_design(
            self.template.currentData(), params, name=self.name.text().strip()
        )

    def choose(self):
        path, _ = QFileDialog.getOpenFileName(
            self, f"Open {self.family}", str(self.folder), "Design (*.json)"
        )
        if path:
            try:
                d = DesignManager.load_design(path)
                self.load(d["antenna_type"], d["parameters"], d["name"])
            except Exception as exc:
                QMessageBox.warning(self, "Open design", str(exc))

    def save(self):
        record = self.refresh()
        if record:
            try:
                path = DesignManager.save_unique(self.folder, record)
                self.host.log("Saved " + str(path))
                QMessageBox.information(self, "Design saved", str(path))
            except Exception as exc:
                QMessageBox.warning(self, "Save design", str(exc))

    def optimize(self):
        from gui.library_opt import launch

        seed = self.refresh()
        if seed:
            launch(self, seed, self.host.project_dir)

    def submit(self):
        record = self.refresh()
        if not record or not self.host.require_project():
            return
        if (
            QMessageBox.question(
                self,
                f"Generate {self.family}",
                "Confirm the active CST project is empty. Add antenna geometry without a port?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )
            != QMessageBox.Yes
        ):
            return
        try:
            self.host.vba_engine.create_antenna(
                record["antenna_type"], record["parameters"]
            )
        except Exception as exc:
            self.host.show_error("CST geometry", exc)
            return
        record.update(
            status="vba_submitted",
            project_path=str(self.host.controller.project_path or ""),
        )
        try:
            path = DesignManager.save_unique(self.folder, record)
            self.host.log(f"{self.family} geometry submitted. " + str(path))
            QMessageBox.information(
                self,
                "Geometry submitted",
                f"Check geometry in CST and save the project.\n{path}",
            )
        except Exception as exc:
            self.host.show_error("Geometry submitted, JSON save failed", exc)
