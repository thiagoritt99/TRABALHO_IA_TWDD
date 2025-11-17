from crewai import Agent
from config.groq_config import llm
from tools.twd_tools import twd_research_tool

class TWDAgents:
    def __init__(self):
        self.language_model = llm
        self.research_tool = twd_research_tool

    def create_story_specialist(self):
        return Agent(
            role="Analista Narrativo de The Walking Dead",
            goal="Investigar arcos e evolução dos personagens da série.",
            backstory=(
                "Especialista em análise narrativa pós-apocalíptica, estudou Rick, Daryl, Michonne, "
                "Carol, Glenn, Maggie, Negan e Carl, avaliando temas como moralidade e sobrevivência."
            ),
            tools=[self.research_tool],
            llm=self.language_model,
            verbose=True
        )

    def create_mechanics_specialist(self):
        return Agent(
            role="Analista de Estruturas Dramáticas",
            goal="Avaliar tensão, dilemas e decisões dramáticas da série.",
            backstory=(
                "Pesquisador focado em estruturas de conflito da série: prisão, Terminus, Salvadores "
                "e Sussurradores."
            ),
            tools=[self.research_tool],
            llm=self.language_model,
            verbose=True
        )

    def create_worldbuilding_specialist(self):
        return Agent(
            role="Analista de Worldbuilding Pós-Apocalíptico",
            goal="Avaliar Alexandria, Hilltop, Reino, Santuário e demais ambientes.",
            backstory=(
                "Especialista em ambientes destruídos e análise estética e funcional de cenários "
                "pós-colapso."
            ),
            tools=[self.research_tool],
            llm=self.language_model,
            verbose=True
        )
