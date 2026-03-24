def skill_gap(role, skills):
    
    #Define required skills for each role
    role_skills = {
        "engineering": [
            "problem solving", "mathematics", "data structures",
            "algorithms", "projects", "programming"
        ],
        
        "teacher": [
            "communication", "subject knowledge", "presentation",
            "classroom management", "lesson planning"
        ],
        
        "accountant": [
            "accounting", "excel", "taxation",
            "financial analysis", "bookkeeping"
        ],
        
        "healthcare": [
            "patient care", "medical knowledge", "diagnosis",
            "communication", "clinical skills"
        ],
        
        "designer": [
            "creativity", "ui ux", "figma",
            "photoshop", "visual design"
        ]
    }

    role = str(role).lower().strip()
    #Get required skills for predicted role
    required = role_skills.get(role, [])

    #Normalize 
    skills = [s.lower() for s in skills]
    required = [r.lower() for r in required]

    #Find missing skills
    missing = [r for r in required if r not in skills]

    return missing