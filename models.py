from dataclasses import asdict, dataclass, field
from typing import Dict, List


@dataclass
class StudentProfile:
    """Single source of truth for student financial data (monthly CAD)."""

    # Personal
    name: str
    university: str
    program: str
    year_of_study: int

    # Monthly income (CAD)
    part_time_job: float = 0.0
    parental_support: float = 0.0
    scholarships: float = 0.0
    other_income: float = 0.0

    # Monthly expenses (CAD)
    rent: float = 0.0
    groceries: float = 0.0
    eating_out: float = 0.0
    transportation: float = 0.0
    tuition_monthly: float = 0.0
    subscriptions: float = 0.0
    entertainment: float = 0.0
    clothing: float = 0.0
    other_expenses: float = 0.0

    # Debt & goals
    student_loan_balance: float = 0.0
    credit_card_debt: float = 0.0
    savings_goal: str = ""
    financial_goals: List[str] = field(default_factory=list)

    # Side hustle info
    available_hours_per_week: int = 10
    skills: List[str] = field(default_factory=list)
    has_car: bool = False
    location: str = "Toronto, Canada"

    @property
    def total_monthly_income(self) -> float:
        return (
            self.part_time_job
            + self.parental_support
            + self.scholarships
            + self.other_income
        )

    @property
    def total_monthly_expenses(self) -> float:
        return (
            self.rent
            + self.groceries
            + self.eating_out
            + self.transportation
            + self.tuition_monthly
            + self.subscriptions
            + self.entertainment
            + self.clothing
            + self.other_expenses
        )

    @property
    def monthly_surplus_deficit(self) -> float:
        return self.total_monthly_income - self.total_monthly_expenses

    @property
    def is_in_deficit(self) -> bool:
        return self.monthly_surplus_deficit < 0

    def to_summary(self) -> str:
        """Nicely formatted context string for agent prompts (monthly CAD)."""
        income_section = (
            f"Part-time job: ${self.part_time_job:.2f}\n"
            f"Parental support: ${self.parental_support:.2f}\n"
            f"Scholarships: ${self.scholarships:.2f}\n"
            f"Other income: ${self.other_income:.2f}\n"
            f"Total monthly income: ${self.total_monthly_income:.2f}"
        )

        expenses_section = (
            f"Rent: ${self.rent:.2f}\n"
            f"Groceries: ${self.groceries:.2f}\n"
            f"Eating out: ${self.eating_out:.2f}\n"
            f"Transportation: ${self.transportation:.2f}\n"
            f"Tuition (monthly): ${self.tuition_monthly:.2f}\n"
            f"Subscriptions: ${self.subscriptions:.2f}\n"
            f"Entertainment: ${self.entertainment:.2f}\n"
            f"Clothing: ${self.clothing:.2f}\n"
            f"Other expenses: ${self.other_expenses:.2f}\n"
            f"Total monthly expenses: ${self.total_monthly_expenses:.2f}"
        )

        debt_goals_section = (
            f"Student loan balance: ${self.student_loan_balance:.2f}\n"
            f"Credit card debt: ${self.credit_card_debt:.2f}\n"
            f"Savings goal: {self.savings_goal or 'Not set'}\n"
            f"Financial goals: {', '.join(self.financial_goals) if self.financial_goals else 'None listed'}"
        )

        side_hustle_section = (
            f"Available hours per week: {self.available_hours_per_week}\n"
            f"Skills: {', '.join(self.skills) if self.skills else 'None listed'}\n"
            f"Has car: {'Yes' if self.has_car else 'No'}\n"
            f"Location: {self.location}"
        )

        surplus_label = "Monthly surplus" if not self.is_in_deficit else "Monthly deficit"
        surplus_value = f"${self.monthly_surplus_deficit:.2f}"

        return (
            "PERSONAL\n"
            f"Name: {self.name}\n"
            f"University: {self.university}\n"
            f"Program: {self.program}\n"
            f"Year of study: {self.year_of_study}\n\n"
            "MONTHLY INCOME (CAD)\n"
            f"{income_section}\n\n"
            "MONTHLY EXPENSES (CAD)\n"
            f"{expenses_section}\n\n"
            "DEBT & GOALS\n"
            f"{debt_goals_section}\n\n"
            "SIDE HUSTLE INFO\n"
            f"{side_hustle_section}\n\n"
            f"{surplus_label}: {surplus_value}"
        )

    # Backwards-compatible prompt helper
    def to_prompt_context(self) -> str:
        return self.to_summary()

    def to_dict(self) -> Dict:
        return asdict(self)


if __name__ == "__main__":  # quick manual check
    sample = StudentProfile(
        name="Casey Lee",
        university="University of Toronto",
        program="Computer Science (Co-op)",
        year_of_study=2,
        part_time_job=1200.0,
        parental_support=200.0,
        scholarships=350.0,
        other_income=150.0,
        rent=950.0,
        groceries=320.0,
        eating_out=120.0,
        transportation=140.0,
        tuition_monthly=600.0,
        subscriptions=45.0,
        entertainment=90.0,
        clothing=60.0,
        other_expenses=110.0,
        student_loan_balance=6500.0,
        credit_card_debt=800.0,
        savings_goal="Build $1,500 emergency fund in 6 months",
        financial_goals=["Pay off credit card", "Start emergency fund"],
        available_hours_per_week=10,
        skills=["Python", "Tutoring", "Writing"],
        has_car=False,
        location="Toronto, Canada",
    )
    print(sample.to_summary())
