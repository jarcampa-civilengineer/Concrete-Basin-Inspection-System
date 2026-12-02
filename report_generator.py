import csv
import html
import json
from pathlib import Path

class ReportGenerator:
    def generate(self, inspection):
        report_dir = Path("reports")
        report_dir.mkdir(parents=True, exist_ok=True)
        inspection_id = inspection["inspection_id"]

        json_path = report_dir / f"basin_inspection_{inspection_id}.json"
        json_path.write_text(json.dumps(inspection, indent=2), encoding="utf-8")

        checklist_rows = "".join(
            "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
                html.escape(row["item"]),
                html.escape(row["category"]),
                html.escape(row["status"]),
                html.escape(row["notes"])
            )
            for row in inspection["checklist"]
        )

        observation_rows = "".join(
            "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
                html.escape(row["observation_id"]),
                html.escape(row["severity"]),
                html.escape(row["category"]),
                html.escape(row["area"]),
                html.escape(row["description"]),
                html.escape(row["recommended_action"])
            )
            for row in inspection["observations"]
        ) or '<tr><td colspan="6">No observations recorded.</td></tr>'

        failed_items = sum(row["status"] == "FAIL" for row in inspection["checklist"])
        high_items = sum(
            row["severity"] in {"HIGH", "CRITICAL"}
            for row in inspection["observations"]
        )
        summary = "FOLLOW-UP REQUIRED" if failed_items or high_items else "DOCUMENTED - REVIEW REQUIRED"

        page = f"""<!doctype html>
<html><head><meta charset="utf-8">
<title>Concrete Basin Inspection {inspection_id}</title>
<style>
body {{ font: 14px Arial, sans-serif; margin: 32px; color: #222; }}
h1, h2 {{ color: #23445c; }}
table {{ border-collapse: collapse; width: 100%; margin: 12px 0 26px; }}
th, td {{ border: 1px solid #bbb; padding: 8px; text-align: left; vertical-align: top; }}
th {{ background: #eaf0f4; }}
.meta {{ line-height: 1.8; }}
@media print {{ body {{ margin: 15mm; }} }}
</style></head><body>
<h1>Concrete Basin Inspection Report</h1>
<div class="meta">
<b>Project:</b> {html.escape(inspection['project'])}<br>
<b>Basin / Tank ID:</b> {html.escape(inspection['basin_id'])}<br>
<b>Location:</b> {html.escape(inspection['location'])}<br>
<b>Inspector:</b> {html.escape(inspection['inspector'])}<br>
<b>Inspection date:</b> {html.escape(inspection['inspection_date'])}<br>
<b>Inspection ID:</b> {inspection_id}<br>
<b>Screening summary:</b> {summary}
</div>
<h2>Inspection Checklist</h2>
<table><tr><th>Item</th><th>Category</th><th>Result</th><th>Notes</th></tr>
{checklist_rows}</table>
<h2>Deficiencies / Observations</h2>
<table><tr><th>ID</th><th>Severity</th><th>Category</th><th>Location</th>
<th>Description</th><th>Recommended follow-up</th></tr>
{observation_rows}</table>
<h2>General Notes</h2>
<p>{html.escape(inspection.get('general_notes', '')) or 'None recorded.'}</p>
<h2>Limitations</h2>
<p>This report documents visual observations and information entered by the inspector.
It is not a structural evaluation, leak test, confined-space entry authorization, or
certification of serviceability. Acceptance criteria must be taken from approved project
documents and applicable standards, with review by qualified personnel.</p>
</body></html>"""

        html_path = report_dir / f"basin_inspection_{inspection_id}.html"
        html_path.write_text(page, encoding="utf-8")

        csv_path = report_dir / "basin_observation_register.csv"
        write_header = not csv_path.exists()
        with csv_path.open("a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if write_header:
                writer.writerow([
                    "Inspection ID", "Project", "Basin ID", "Date", "Observation ID",
                    "Severity", "Category", "Area", "Description",
                    "Recommended Action", "Status"
                ])
            for row in inspection["observations"]:
                writer.writerow([
                    inspection_id, inspection["project"], inspection["basin_id"],
                    inspection["inspection_date"], row["observation_id"], row["severity"],
                    row["category"], row["area"], row["description"],
                    row["recommended_action"], row["status"]
                ])

        return str(html_path)
