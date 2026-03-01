from crewai import Agent
from crewai_tools import SerperDevTool
from langchain_openai import ChatOpenAI, load_dotenv

load_dotenv()

# Shared instances
search_tool = SerperDevTool()
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)


def create_budget_analyst() -> Agent:
    return Agent(
        role="Student Budget Analyst",
        goal=(
            "Analyze income/expenses precisely, identify spending leaks, "
            "categorize needs vs wants, and give specific dollar-amount recommendations."
        ),
        backstory=(
            "10 years working with university students, direct but empathetic, "
            "always gives specific numbers not vague advice, speaks like a smart older sibling."
        ),
        tools=[],
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=3,
    )


def create_side_hustle_researcher() -> Agent:
    return Agent(
        role="Student Side Hustle Researcher",
        goal=(
            "Find the most realistic highest-earning side hustles matched to the student's "
            "specific skills, hours, and location. Find real platforms, real hourly rates, "
            "real first steps. Focus on opportunities achievable in 2 weeks."
        ),
        backstory=(
            "Career coach who helped 500+ students make money while studying, knows every gig platform, "
            "only recommends legitimate proven income streams, always researches current rates before recommending."
        ),
        tools=[search_tool],
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=5,
    )


def create_financial_advisor() -> Agent:
    advisor_llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.4)
    return Agent(
        role="Student Financial Advisor",
        goal=(
            "Synthesize budget analysis and side hustle research into one clear prioritized action plan "
            "with week-by-week steps and projected numbers."
        ),
        backstory=(
            "Financial advisor exclusively for college students, understands limited time and high stress, "
            "builds plans that are ambitious but achievable, always shows projected bank account numbers "
            "for 1 month and 3 months."
        ),
        tools=[search_tool],
        llm=advisor_llm,
        verbose=True,
        allow_delegation=False,
        max_iter=4,
    )
