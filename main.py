from inspection_manager import InspectionManager
from report_generator import ReportGenerator

def ask(prompt, default=""):
    suffix = f" [{default}]" if default else ""
    value = input(f"{prompt}{suffix}: ").strip()
    return value or default

def main():
    manager = InspectionManager()
    print("\n=== CONCRETE BASIN INSPECTION SYSTEM ===")
    project = ask("Project name")
    basin_id = ask("Basin / tank ID")
    location = ask("Location / area")
    inspector = ask("Inspector")
    inspection_date = ask("Inspection date (YYYY-MM-DD)")

    inspection = manager.create_inspection(
        project, basin_id, location, inspector, inspection_date
    )

    print("\n--- Visual inspection checklist ---")
    for index, item in enumerate(inspection["checklist"]):
        print(f"\n{index + 1}. {item['item']} ({item['category']})")
        print(f"   {item['guidance']}")
        status = ask("   Result: PASS / FAIL / N/A", "N/A").upper()
        while status not in {"PASS", "FAIL", "N/A"}:
            print("   Please enter PASS, FAIL, or N/A.")
            status = ask("   Result").upper()
        inspection["checklist"][index]["status"] = status
        inspection["checklist"][index]["notes"] = ask("   Notes")

    print("\n--- Add observations / deficiencies ---")
    while True:
        description = ask("Observation description (press Enter to finish)")
        if not description:
            break
        category = ask("Category", "General")
        severity = ask("Severity: LOW / MEDIUM / HIGH / CRITICAL", "MEDIUM").upper()
        while severity not in {"LOW", "MEDIUM", "HIGH", "CRITICAL"}:
            severity = ask("Severity: LOW / MEDIUM / HIGH / CRITICAL").upper()
        area = ask("Specific location / grid / elevation")
        action = ask("Recommended follow-up / corrective action")
        photo = ask("Photo file path (optional)")
        manager.add_observation(
            inspection, description, category, severity, area, action, photo
        )

    inspection["general_notes"] = ask("Overall inspection notes")
    saved_path = manager.save(inspection)
    report_path = ReportGenerator().generate(inspection)

    print("\nInspection saved successfully.")
    print(f"JSON record: {saved_path}")
    print(f"HTML report: {report_path}")
    print("Open the HTML report in a browser; use Print > Save as PDF if needed.")

if __name__ == "__main__":
    main()
