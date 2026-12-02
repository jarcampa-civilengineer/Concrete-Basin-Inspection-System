from checklist import build_checklist
from models import create_inspection, create_observation
from validators import required, validate_date, validate_severity
from storage import save_inspection, load_inspections

class InspectionManager:
    def create_inspection(self, project, basin_id, location, inspector, inspection_date):
        project = required(project, "Project name")
        basin_id = required(basin_id, "Basin ID")
        inspector = required(inspector, "Inspector")
        inspection_date = validate_date(inspection_date)
        return create_inspection(
            project, basin_id, location.strip(), inspector,
            inspection_date, build_checklist()
        )

    def add_observation(self, inspection, description, category, severity,
                        area, action, photo=""):
        description = required(description, "Observation description")
        severity = validate_severity(severity)
        inspection["observations"].append(
            create_observation(description, category, severity, area, action, photo)
        )

    def save(self, inspection):
        return save_inspection(inspection)

    def history(self):
        return load_inspections()
