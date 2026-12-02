# Concrete Basin Inspection System

A small Python command-line application for documenting visual inspections of concrete basins, tanks, and water-treatment structures.

## Requirements
- Python 3.9 or newer
- No third-party packages required

## Run
```bash
python main.py
```

## Workflow
1. Enter project, basin/tank ID, location, inspector, and inspection date.
2. Complete the visual checklist using PASS, FAIL, or N/A.
3. Add observations or deficiencies, severity, location, and recommended follow-up.
4. Save the inspection and generate an HTML report.

## Project files
- `main.py` — command-line interface and inspection workflow
- `models.py` — inspection and observation data structures
- `checklist.py` — visual inspection checklist prompts
- `validators.py` — input validation
- `inspection_manager.py` — creates and manages inspection records
- `storage.py` — saves inspection data as JSON
- `report_generator.py` — creates HTML, JSON, and CSV reports

## Generated output
- `data/inspection_<ID>.json` — saved inspection record
- `reports/basin_inspection_<ID>.html` — printable inspection report
- `reports/basin_inspection_<ID>.json` — report data copy
- `reports/basin_observation_register.csv` — cumulative observation register

Open the HTML report in a browser and select **Print → Save as PDF** to create a PDF copy.

## Engineering and safety limitations
This tool is for documentation and preliminary visual screening only. It does not determine structural adequacy, watertightness, code compliance, or acceptance. Inspection access must follow project safety procedures; entry into a basin may require a formal confined-space program. Use approved drawings, specifications, testing procedures, and qualified engineering review for acceptance decisions.
