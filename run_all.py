"""Run the independent Week 2 scripts in the project directory."""
import subprocess
import sys

for script in ["lesson.py", "statistics_workshop.py", "learn_one_weight.py",
               "study_statistics.py", "gradient_descent.py"]:
    print(f"\\n===== Running {script} =====")
    subprocess.run([sys.executable, script], check=True)
