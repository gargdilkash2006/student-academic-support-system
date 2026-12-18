"""
Startup runner for EduPulse AI Student Performance & Academic Support Studio.
"""

import sys
import os
import uvicorn

if __name__ == "__main__":
    project_root = os.path.dirname(os.path.abspath(__file__))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

    print("=" * 65)
    print("EduPulse AI - Student Performance & Academic Early Support Studio")
    print("=" * 65)
    print("Starting web server at: http://127.0.0.1:8500")
    print("Open http://localhost:8500 in your browser to access the system.")
    print("=" * 65)

    uvicorn.run("app:app", host="127.0.0.1", port=8500, reload=False)
