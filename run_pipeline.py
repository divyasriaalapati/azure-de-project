import subprocess
import sys

steps = [
    "src/ingest.py",
    "src/transform_silver.py",
    "src/model_gold.py",
    "src/quality_checks.py",
]

for step in steps:
    print(f"\n--- Running {step} ---")
    result = subprocess.run([sys.executable, step])
    if result.returncode != 0:
        print(f"Pipeline stopped at {step}!")
        sys.exit(result.returncode)

print("\nPIPELINE COMPLETED SUCCESSFULLY!")
