"""Left-Right Atlas -- one-command entry point.

Runs the full pipeline:
  1. prints the quantitative findings (spectrum analysis + partisan-tenure comparison)
  2. regenerates all nine figures into ../figures

Usage:  python src/main.py
"""
import analysis
import figures
import tenure


def main():
    analysis.report()
    print("\n\n")
    tenure.report()
    tenure.uk_report()
    print("\nBuilding figures into ../figures ...")
    figures.build_all()
    tenure.build_all()
    print("\nAll done. See the figures/ folder and README.md.")


if __name__ == "__main__":
    main()
