from datetime import datetime
from uuid import uuid4

def create_inspection(project, basin_id, location, inspector, inspection_date, checklist):
    return {
        "inspection_id": str(uuid4())[:8].upper(),
        "project": project,
        "basin_id": basin_id,
        "location": location,
        "inspector": inspector,
        "inspection_date": inspection_date,
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "checklist": checklist,
        "observations": [],
        "general_notes": ""
    }

def create_observation(description, category, severity, area, action, photo=""):
    return {
        "observation_id": str(uuid4())[:8].upper(),
        "description": description,
        "category": category,
        "severity": severity,
        "area": area,
        "recommended_action": action,
        "photo_path": photo,
        "status": "OPEN"
    }
