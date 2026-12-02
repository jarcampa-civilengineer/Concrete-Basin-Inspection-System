CHECKLIST_ITEMS = [
    ("Concrete surfaces", "Check accessible surfaces for cracking, spalling, scaling, honeycombing, or exposed reinforcement.", "Structural"),
    ("Leakage and seepage", "Record visible leakage, damp areas, staining, or evidence of water migration.", "Water-tightness"),
    ("Construction and expansion joints", "Review visible joint continuity, sealant condition, and signs of separation.", "Joints"),
    ("Waterstops", "Record visible damage or discontinuity where waterstops are exposed or accessible.", "Waterproofing"),
    ("Pipe penetrations and sleeves", "Check visible annular gaps, seals, cracking, and damage around penetrations.", "Mechanical"),
    ("Protective coatings / lining", "Look for blistering, peeling, abrasion, holidays, or other visible coating defects.", "Coating"),
    ("Inlet, outlet, and overflow areas", "Check accessible channels, openings, baffles, and transitions for damage or obstruction.", "Hydraulic"),
    ("Top slab and access openings", "Review accessible surfaces, hatches, covers, ladders, and handrails.", "Access"),
    ("Settlement and alignment indicators", "Note visible differential movement, offsets, distortion, or unusual alignment.", "Structural"),
    ("Housekeeping and debris", "Record sediment, debris, loose materials, and access obstructions.", "Maintenance"),
    ("Safety and access conditions", "Record observed access hazards and any restrictions affecting inspection.", "Safety"),
]

def build_checklist():
    return [
        {
            "item": item,
            "guidance": guidance,
            "category": category,
            "status": "NOT REVIEWED",
            "notes": ""
        }
        for item, guidance, category in CHECKLIST_ITEMS
    ]
