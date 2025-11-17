import os
from dotenv import load_dotenv
from crewai import Crew, Process
from agents.twd_agents import TWDAgents
from agents.twd_tasks import TWDTasks

def main():
    load_dotenv()

    if not os.getenv("GROQ_API_KEY"):
        print("ERRO: GROQ_API_KEY não encontrada no .env")
        return

    print("="*72)
    print(" SISTEMA MULTIAGENTE – THE WALKING DEAD ")
    print("="*72)

    try:
        agent_manager = TWDAgents()
        task_manager = TWDTasks()

        narrative_agent = agent_manager.create_story_specialist()
        mechanics_agent = agent_manager.create_mechanics_specialist()
        world_agent = agent_manager.create_worldbuilding_specialist()

        narrative_task = task_manager.create_story_analysis(narrative_agent)
        mechanics_task = task_manager.create_mechanics_analysis(mechanics_agent)
        world_task = task_manager.create_worldbuilding_analysis(world_agent)
        final_task = task_manager.create_final_report(narrative_agent)

        crew = Crew(
            agents=[narrative_agent, mechanics_agent, world_agent],
            tasks=[narrative_task, mechanics_task, world_task, final_task],
            process=Process.sequential,
            verbose=True
        )

        result = crew.kickoff()

        output_dir = "outputs"
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir,"analise_twd_completa.txt"),"w",encoding="utf-8") as f:
            f.write(str(result))

        print("ANÁLISE CONCLUÍDA COM SUCESSO")

    except Exception as e:
        print("Erro:", e)

if __name__ == "__main__":
    main()
