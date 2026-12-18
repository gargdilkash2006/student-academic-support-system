"""
Subject Knowledge Base, Resource Directory, and Subject-Wise Gap Analytics for EduPulse AI.
"""

from typing import Dict, Any, List


# Comprehensive Subject Curated Resource Directory (YouTube Channels, Playlists, and High-Yield Notes)
SUBJECT_RESOURCE_DB = {
    "mathematics": {
        "name": "Mathematics & Calculus / Linear Algebra",
        "aliases": ["math", "maths", "calculus", "linear algebra", "statistics", "applied mathematics", "engineering math", "probability"],
        "icon": "📐",
        "youtube_channels": [
            {
                "name": "3Blue1Brown",
                "focus": "Visual intuition for Linear Algebra, Calculus, and Neural Networks",
                "url": "https://www.youtube.com/@3blue1brown",
                "recommended_playlist": "Essence of Linear Algebra & Essence of Calculus",
                "badge": "Top Visual Explanations"
            },
            {
                "name": "Professor Leonard",
                "focus": "Complete, comprehensive university lecture walkthroughs (Calc I, II, III, Diff Equations)",
                "url": "https://www.youtube.com/@ProfessorLeonard",
                "recommended_playlist": "Calculus 1 & 2 Full University Courses",
                "badge": "Full Course Lectures"
            },
            {
                "name": "StatQuest with Josh Starmer",
                "focus": "Clear, intuitive breakdown of Statistics, Probability distributions, and ML math",
                "url": "https://www.youtube.com/@statquest",
                "recommended_playlist": "Statistics Fundamentals & Machine Learning Math",
                "badge": "Statistics Master"
            },
            {
                "name": "Khan Academy",
                "focus": "Step-by-step concept mastery, practice problems, and exam revision",
                "url": "https://www.youtube.com/@khanacademy",
                "recommended_playlist": "Multivariable Calculus & Linear Algebra",
                "badge": "Foundation Concepts"
            }
        ],
        "notes_and_cheatsheets": [
            {"title": "Paul's Online Math Notes", "desc": "Legendary tutorial notes, formulas & cheat sheets for Calculus I–III and Differential Equations.", "url": "https://tutorial.math.lamar.edu/"},
            {"title": "MIT OpenCourseWare 18.06 Linear Algebra", "desc": "Prof. Gilbert Strang's open lecture notes, summaries, and problem sets.", "url": "https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/"},
            {"title": "Calculus & Formula Cheat Sheet (PDF)", "desc": "High-yield derivatives, integrals, series, and trigonometric identities summary.", "url": "https://tutorial.math.lamar.edu/cheat_sheets.aspx"}
        ],
        "study_tips": "Focus on working through 5–8 practice problems daily rather than passive reading. Master core proofs and formula derivations."
    },
    "dsa": {
        "name": "Data Structures & Algorithms (DSA)",
        "aliases": ["dsa", "data structures", "algorithms", "c++", "competitive programming", "problem solving"],
        "icon": "⚡",
        "youtube_channels": [
            {
                "name": "Abdul Bari",
                "focus": "Gold standard algorithmic complexity, dynamic programming, and greedy algorithms",
                "url": "https://www.youtube.com/@abdul_bari",
                "recommended_playlist": "Algorithms Full Course Playlist",
                "badge": "Master Algorithm Design"
            },
            {
                "name": "take U forward (Striver)",
                "focus": "Step-by-step DSA sheets, interview problems, graph algorithms, and DP",
                "url": "https://www.youtube.com/@takeUforward",
                "recommended_playlist": "Striver's A2Z DSA Course & Sheet",
                "badge": "Industry & Interview Prep"
            },
            {
                "name": "NeetCode",
                "focus": "Concise LeetCode visual walkthroughs and pattern-based algorithm explanations",
                "url": "https://www.youtube.com/@NeetCode",
                "recommended_playlist": "NeetCode 150 & Core Patterns",
                "badge": "Pattern Problem Solving"
            },
            {
                "name": "freeCodeCamp.org",
                "focus": "Comprehensive 10+ hour deep dive courses on Trees, Graphs, and Sorting",
                "url": "https://www.youtube.com/@freecodecamp",
                "recommended_playlist": "Data Structures and Algorithms for Beginners",
                "badge": "Full Length Bootcamps"
            }
        ],
        "notes_and_cheatsheets": [
            {"title": "Striver's SDE Sheet & Notes", "desc": "Curated topic-wise problems with explanations and time-complexity breakdown.", "url": "https://takeuforward.org/strivers-a2z-dsa-course/strivers-a2z-dsa-course-sheet-2/"},
            {"title": "Tech Interview Handbook (Yangshun)", "desc": "Cheatsheets for arrays, binary trees, recursion, graphs, and dynamic programming.", "url": "https://www.techinterviewhandbook.org/algorithms/study-cheatsheet/"},
            {"title": "Big-O Algorithm Complexity Cheat Sheet", "desc": "Quick lookup table for worst/average case time and space complexities.", "url": "https://www.bigocheatsheet.com/"}
        ],
        "study_tips": "Dry-run algorithms on paper before coding. Categorize problems by pattern (Two Pointers, Sliding Window, DFS/BFS, Memoization)."
    },
    "dbms": {
        "name": "Database Management Systems (DBMS) & SQL",
        "aliases": ["dbms", "database", "sql", "relational database", "nosql", "rdbms", "mysql", "postgresql"],
        "icon": "🗄️",
        "youtube_channels": [
            {
                "name": "Gate Smashers",
                "focus": "Clear, exam-focused university lectures on Normalization, ACID properties, ER models, and indexing",
                "url": "https://www.youtube.com/@GateSmashers",
                "recommended_playlist": "DBMS Full Playlist by Varun Singla",
                "badge": "Exam & Concept King"
            },
            {
                "name": "Alex The Analyst",
                "focus": "Practical SQL querying, joins, aggregations, window functions, and real-world database projects",
                "url": "https://www.youtube.com/@AlexTheAnalyst",
                "recommended_playlist": "SQL for Data & Analytics Full Bootcamp",
                "badge": "Hands-On SQL"
            },
            {
                "name": "Kudvenkat",
                "focus": "Detailed step-by-step SQL Server, stored procedures, triggers, and transactions",
                "url": "https://www.youtube.com/@kudvenkat",
                "recommended_playlist": "SQL Server Tutorial for Beginners",
                "badge": "In-Depth Explanations"
            }
        ],
        "notes_and_cheatsheets": [
            {"title": "Stanford Database Course Notes", "desc": "Relational algebra, SQL query optimization, and transaction management.", "url": "https://web.stanford.edu/class/cs145/"},
            {"title": "SQLBolt Interactive Practice Notes", "desc": "Interactive lessons covering SELECT, JOINs, subqueries, and table constraints.", "url": "https://sqlbolt.com/"},
            {"title": "DBMS Normalization & ACID Cheat Sheet", "desc": "1NF to BCNF rules, dependency preservation, and lock protocols.", "url": "https://www.geeksforgeeks.org/dbms/"}
        ],
        "study_tips": "Practice writing nested subqueries and JOINs hands-on. Master functional dependencies and normal form decompositions."
    },
    "ml_ai": {
        "name": "Machine Learning & Artificial Intelligence (AI)",
        "aliases": ["machine learning", "ml", "ai", "artificial intelligence", "deep learning", "nlp", "data science"],
        "icon": "🤖",
        "youtube_channels": [
            {
                "name": "DeepLearning.AI (Andrew Ng)",
                "focus": "The world benchmark Machine Learning Specialization and Generative AI fundamentals",
                "url": "https://www.youtube.com/@Deeplearningai",
                "recommended_playlist": "Machine Learning Specialization Walkthroughs",
                "badge": "Industry Standard"
            },
            {
                "name": "StatQuest with Josh Starmer",
                "focus": "Linear Regression, Trees, SVMs, PCA, Neural Networks explained step-by-step",
                "url": "https://www.youtube.com/@statquest",
                "recommended_playlist": "Machine Learning From Scratch",
                "badge": "Intuitive AI Math"
            },
            {
                "name": "Krish Naik",
                "focus": "Complete end-to-end Python ML tutorials, Scikit-learn pipelines, and deployment",
                "url": "https://www.youtube.com/@krishnaik06",
                "recommended_playlist": "Complete Machine Learning Roadmap",
                "badge": "Practical Python ML"
            }
        ],
        "notes_and_cheatsheets": [
            {"title": "Stanford CS229 Machine Learning Cheat Sheets", "desc": "Supervised learning, unsupervised learning, deep learning, and tips by Afshine Amidi.", "url": "https://stanford.edu/~shervine/teaching/cs-229/"},
            {"title": "Scikit-Learn User Guide & Cheatsheet", "desc": "Official model selection, preprocessing, and evaluation metrics reference.", "url": "https://scikit-learn.org/stable/user_guide.html"},
            {"title": "Deep Learning Visual Notes", "desc": "Loss functions, backpropagation, and CNN/RNN architectures summary.", "url": "https://www.deeplearningbook.org/"}
        ],
        "study_tips": "Balance theoretical gradient descent/loss function math with hands-on coding. Validate metrics (Precision, Recall, ROC-AUC) beyond accuracy."
    },
    "os_networks": {
        "name": "Operating Systems & Computer Networks",
        "aliases": ["operating systems", "os", "computer networks", "cn", "networks", "linux", "networking"],
        "icon": "🖥️",
        "youtube_channels": [
            {
                "name": "Gate Smashers",
                "focus": "Process scheduling, synchronization, deadlock, paging, OSI layers, TCP/IP, and routing",
                "url": "https://www.youtube.com/@GateSmashers",
                "recommended_playlist": "Operating Systems & Computer Networks Full Series",
                "badge": "Top University Playlist"
            },
            {
                "name": "Neso Academy",
                "focus": "Clear digital whiteboard lectures covering IP addressing, subnetting, and thread models",
                "url": "https://www.youtube.com/@nesoacademy",
                "recommended_playlist": "Computer Networks & OS Series",
                "badge": "Detailed Whiteboard Lessons"
            },
            {
                "name": "NetworkChuck",
                "focus": "Engaging, practical networking tutorials on subnetting, DNS, routing, and packets",
                "url": "https://www.youtube.com/@NetworkChuck",
                "recommended_playlist": "CCNA & Networking Fundamentals",
                "badge": "Hands-On & Fun"
            }
        ],
        "notes_and_cheatsheets": [
            {"title": "OSTEP (Operating Systems: Three Easy Pieces)", "desc": "Free open-source textbook covering Virtualization, Concurrency, and Persistence.", "url": "https://pages.cs.wisc.edu/~remzi/OSTEP/"},
            {"title": "Computer Networking: A Top-Down Approach Notes", "desc": "Kurose & Ross summary notes covering Application to Physical layers.", "url": "https://gaia.cs.umass.edu/kurose_ross/online_lectures.htm"},
            {"title": "Subnetting & OSI Model Quick Cheat Sheet", "desc": "CIDR notation, IPv4/IPv6 headers, and TCP 3-way handshake diagram.", "url": "https://packetlife.net/library/cheat-sheets/"}
        ],
        "study_tips": "Practice calculating subnet masks and process scheduling gantt charts (FCFS, SJF, Round Robin) by hand."
    },
    "general": {
        "name": "General Engineering, Science & Programming",
        "aliases": ["physics", "chemistry", "electronics", "web development", "python", "programming", "general"],
        "icon": "📚",
        "youtube_channels": [
            {
                "name": "freeCodeCamp.org",
                "focus": "Full course bootcamps for Python, Web Development, Java, and C++",
                "url": "https://www.youtube.com/@freecodecamp",
                "recommended_playlist": "Software Engineering & Computer Science Courses",
                "badge": "Comprehensive Bootcamps"
            },
            {
                "name": "The Organic Chemistry Tutor",
                "focus": "Clear problem-solving videos for Physics, Calculus, and Engineering Chemistry",
                "url": "https://www.youtube.com/@TheOrganicChemistryTutor",
                "recommended_playlist": "Physics & Engineering Problem Solving",
                "badge": "Problem Solving Master"
            },
            {
                "name": "CrashCourse",
                "focus": "Engaging high-level overviews of Computer Science, Physics, and Engineering",
                "url": "https://www.youtube.com/@crashcourse",
                "recommended_playlist": "Crash Course Computer Science",
                "badge": "Conceptual Overview"
            }
        ],
        "notes_and_cheatsheets": [
            {"title": "GeeksforGeeks Core CS Tutorials", "desc": "Comprehensive topic-by-topic computer science notes with code snippets.", "url": "https://www.geeksforgeeks.org/"},
            {"title": "HyperPhysics Concept Maps", "desc": "Interlinked physics concepts, mechanics, thermodynamics, and electromagnetism.", "url": "http://hyperphysics.phy-astr.gsu.edu/hbase/hframe.html"},
            {"title": "Real Python Learning Path", "desc": "Best practices for writing clean, efficient, object-oriented Python code.", "url": "https://realpython.com/"}
        ],
        "study_tips": "Break down large syllabi into weekly milestones. Review lecture notes within 24 hours of class."
    }
}


def find_matching_subject(subject_name: str) -> Dict[str, Any]:
    """Finds best matching subject resource pack from the database."""
    name_clean = subject_name.lower().strip()
    for key, data in SUBJECT_RESOURCE_DB.items():
        if key in name_clean:
            return data
        for alias in data["aliases"]:
            if alias in name_clean:
                return data
    return SUBJECT_RESOURCE_DB["general"]


def analyze_subject_marks_gap(subjects_list: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Analyzes subject-wise marks, calculates required improvement gap to target,
    ranks priority, and generates tailored YouTube & notes recommendations.
    """
    total_obtained = 0.0
    total_max = 0.0
    total_target = 0.0
    analyzed_subjects = []

    for s in subjects_list:
        name = s.get("name", "Subject").strip()
        marks = float(s.get("current_marks", 0.0))
        max_marks = float(s.get("max_marks", 100.0))
        target_marks = float(s.get("target_marks", max_marks * 0.85)) # default 85% target
        credits = float(s.get("credits", 3.0))

        total_obtained += marks
        total_max += max_marks
        total_target += target_marks

        current_pct = round((marks / (max_marks + 1e-6)) * 100.0, 1)
        target_pct = round((target_marks / (max_marks + 1e-6)) * 100.0, 1)
        gap_marks = round(max(0.0, target_marks - marks), 1)
        gap_pct = round(max(0.0, target_pct - current_pct), 1)

        # Determine Urgency & Status
        if current_pct >= target_pct:
            status = "Target Met! (Optimal)"
            urgency = "On-Track"
            badge_color = "#10b981"
            action_summary = "Maintain strong practice and consider mentoring peers."
            suggested_hours = 2.0
        elif gap_pct <= 10.0:
            status = f"Minor Boost Needed (+{gap_pct}%)"
            urgency = "Moderate Priority"
            badge_color = "#3b82f6"
            action_summary = f"Increase score by {gap_marks} marks to reach target ({target_pct}%)."
            suggested_hours = 4.0
        elif gap_pct <= 22.0:
            status = f"High Boost Needed (+{gap_pct}%)"
            urgency = "High Priority"
            badge_color = "#f59e0b"
            action_summary = f"Increase score by {gap_marks} marks to reach target ({target_pct}%). Focus on weak units."
            suggested_hours = 6.5
        else:
            status = f"Critical Increase Needed (+{gap_pct}%)"
            urgency = "Critical Support Required"
            badge_color = "#ef4444"
            action_summary = f"Immediate intervention needed: +{gap_marks} marks (+{gap_pct}%) needed to reach baseline."
            suggested_hours = 9.0

        # Fetch Curated Resources
        matched_resource = find_matching_subject(name)

        analyzed_subjects.append({
            "name": name,
            "current_marks": marks,
            "max_marks": max_marks,
            "target_marks": target_marks,
            "current_percentage": current_pct,
            "target_percentage": target_pct,
            "gap_marks": gap_marks,
            "gap_percentage": gap_pct,
            "status": status,
            "urgency": urgency,
            "badge_color": badge_color,
            "action_summary": action_summary,
            "suggested_weekly_hours": suggested_hours,
            "icon": matched_resource["icon"],
            "category_name": matched_resource["name"],
            "study_tips": matched_resource["study_tips"],
            "youtube_channels": matched_resource["youtube_channels"],
            "notes_and_cheatsheets": matched_resource["notes_and_cheatsheets"],
        })

    # Sort subjects by highest gap first (most critical subjects on top)
    analyzed_subjects = sorted(analyzed_subjects, key=lambda x: x["gap_percentage"], reverse=True)

    overall_current_pct = round((total_obtained / (total_max + 1e-6)) * 100.0, 1) if total_max > 0 else 0.0
    overall_target_pct = round((total_target / (total_max + 1e-6)) * 100.0, 1) if total_max > 0 else 0.0
    overall_gap_pct = round(max(0.0, overall_target_pct - overall_current_pct), 1)

    return {
        "overall_summary": {
            "total_obtained": round(total_obtained, 1),
            "total_max": round(total_max, 1),
            "current_percentage": overall_current_pct,
            "target_percentage": overall_target_pct,
            "overall_gap_percentage": overall_gap_pct,
            "total_subjects": len(subjects_list),
            "critical_count": sum(1 for s in analyzed_subjects if s["urgency"] == "Critical Support Required"),
            "high_priority_count": sum(1 for s in analyzed_subjects if s["urgency"] == "High Priority"),
            "on_track_count": sum(1 for s in analyzed_subjects if s["urgency"] == "On-Track")
        },
        "subjects": analyzed_subjects
    }
