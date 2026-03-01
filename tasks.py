from crewai import Agent, Task

from models import StudentProfile


def create_budget_analysis_task(analyst: Agent, profile: StudentProfile) -> Task:
    summary = profile.to_summary()
    return Task(
        description=(
            "Analyze this student's finances using the provided summary (monthly CAD):\n\n"
            f"{summary}\n\n"
            "Deliver:\n"
            "- Financial health score (1-10) and income stability assessment.\n"
            "- Expense audit table with columns: category | current | status (ESSENTIAL/REDUCIBLE/CUTTABLE) | recommended | monthly saving.\n"
            "- Top 3 spending red flags with exact dollar amounts.\n"
            "- Projected new monthly position after recommended cuts."
        ),
        expected_output=(
            "Markdown report containing all requested sections, including a properly formatted "
            "expense audit table."
        ),
        agent=analyst,
    )


def create_side_hustle_task(
    researcher: Agent, profile: StudentProfile, budget_task: Task
) -> Task:
    skills_str = ", ".join(profile.skills) if profile.skills else "None listed"
    deficit_status = "deficit" if profile.is_in_deficit else "surplus"
    deficit_amount = f"${profile.monthly_surplus_deficit:.2f}"
    return Task(
        description=(
            "Research side hustles tailored to this student. Context:\n"
            f"- Name: {profile.name}\n"
            f"- Location: {profile.location}\n"
            f"- Skills: {skills_str}\n"
            f"- Available hours/week: {profile.available_hours_per_week}\n"
            f"- Has car: {'Yes' if profile.has_car else 'No'}\n"
            f"- Current position: {deficit_status} ({deficit_amount} per month)\n\n"
            "Deliver:\n"
            "- Top 3 hustle recommendations with platform + URL, realistic hourly rate, hours/week needed to cover the deficit, time to first payment, 3 getting-started steps, and a student-friendliness rating.\n"
            '- A "quick win this week" section with one rapid action.'
        ),
        expected_output="Markdown report with structured sections for each opportunity.",
        agent=researcher,
        context=[budget_task],
    )


def create_financial_plan_task(
    advisor: Agent, profile: StudentProfile, budget_task: Task, hustle_task: Task
) -> Task:
    return Task(
        description=(
            f"Synthesize the budget analysis and side-hustle research into a complete plan for {profile.name}.\n\n"
            "Deliver:\n"
            "- 3-sentence executive summary.\n"
            "- This week actions: 5 specific steps.\n"
            "- This month plan and a 3-month roadmap.\n"
            "- Financial projections table: now vs month 1 vs month 3 (income, expenses, surplus, savings).\n"
            f"- Student discounts and campus resources in {profile.location}.\n"
            "- Motivational closing paragraph."
        ),
        expected_output="Full markdown financial plan with all sections and a projections table.",
        agent=advisor,
        context=[budget_task, hustle_task],
    )
