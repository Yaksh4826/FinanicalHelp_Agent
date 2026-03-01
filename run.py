import sys
from typing import Dict

from crew import build_crew
from models import StudentProfile


def _parse_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).strip() or 0)
        except ValueError:
            print("Please enter a number (e.g., 1200.50).")


def demo_profiles() -> Dict[str, StudentProfile]:
    return {
        "1": StudentProfile(
            name="Alex",
            program="Computer Science (co-op)",
            monthly_income=2200,
            tuition=600,
            rent=950,
            groceries=350,
            transport=120,
            other_expenses=180,
            debt_payments=150,
            savings_goal=200,
            hours_available=8,
            notes="Lives downtown, transit pass included in fees.",
        ),
        "2": StudentProfile(
            name="Priya",
            program="Nursing",
            monthly_income=1800,
            tuition=500,
            rent=800,
            groceries=320,
            transport=140,
            other_expenses=200,
            debt_payments=100,
            savings_goal=150,
            hours_available=12,
            notes="Clinical shifts vary; prefers flexible online work.",
        ),
    }


def prompt_for_profile() -> StudentProfile:
    print("🧭 Enter a custom student profile (all amounts in monthly CAD).")
    name = input("Name: ").strip() or "Student"
    program = input("Program: ").strip() or "Unknown program"
    monthly_income = _parse_float("Monthly income (CAD): ")
    tuition = _parse_float("Tuition per month (CAD): ")
    rent = _parse_float("Rent per month (CAD): ")
    groceries = _parse_float("Groceries per month (CAD): ")
    transport = _parse_float("Transport per month (CAD): ")
    other_expenses = _parse_float("Other expenses per month (CAD): ")
    debt_payments = _parse_float("Debt payments per month (CAD): ")
    savings_goal = _parse_float("Savings goal per month (CAD): ")
    hours_available = _parse_float("Hours available weekly for side hustles: ")
    notes = input("Notes (optional): ").strip()

    return StudentProfile(
        name=name,
        program=program,
        monthly_income=monthly_income,
        tuition=tuition,
        rent=rent,
        groceries=groceries,
        transport=transport,
        other_expenses=other_expenses,
        debt_payments=debt_payments,
        savings_goal=savings_goal,
        hours_available=hours_available,
        notes=notes,
    )


def choose_profile() -> StudentProfile:
    demos = demo_profiles()
    print("📋 Choose a demo profile or create your own:")
    for key, profile in demos.items():
        print(f"  {key}) {profile.name} - {profile.program}")
    print("  0) Enter a custom profile")

    choice = input("Selection: ").strip()
    if choice in demos:
        print(f"✅ Loaded demo profile: {demos[choice].name}")
        return demos[choice]
    if choice != "0":
        print("Using custom entry.")
    return prompt_for_profile()


def main() -> int:
    print("🚀 Student Financial Planning Agent (monthly CAD)")
    profile = choose_profile()

    print("🛠️  Building crew and tasks...")
    crew = build_crew(profile)

    print("⏳ Running sequential plan...")
    try:
        result = crew.kickoff()
    except Exception as exc:  # pragma: no cover - runtime errors
        print(f"⚠️  Something went wrong: {exc}")
        return 1

    print("🎯 Plan complete. Final recommendations:\n")
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
