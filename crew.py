from crewai import Crew, Process

from agents import create_agents
from models import StudentProfile
from tasks import create_tasks


def build_crew(profile: StudentProfile) -> Crew:
    agents = create_agents(profile)
    tasks = create_tasks(profile, agents)
    return Crew(
        agents=list(agents.values()),
        tasks=tasks,
        process=Process.sequential,
        verbose=2,
    )
