from crewai import Task

class TWDTasks:
    def create_story_analysis(self, agent):
        return Task(
            description=(
                "ANÁLISE NARRATIVA — Avaliar Rick, Daryl, Michonne, Carol, Glenn, Maggie, Carl e Negan, "
                "examinando desenvolvimento psicológico, escolhas e temas centrais."
            ),
            agent=agent,
            expected_output="Análise narrativa completa."
        )

    def create_mechanics_analysis(self, agent):
        return Task(
            description=(
                "ANÁLISE DRAMÁTICA — Examinar construção de tensão, antagonistas e decisões críticas "
                "na série The Walking Dead."
            ),
            agent=agent,
            expected_output="Análise dramática completa."
        )

    def create_worldbuilding_analysis(self, agent):
        return Task(
            description=(
                "ANÁLISE DE AMBIENTAÇÃO — Avaliar Alexandria, Hilltop, Reino, Santuário, Terminus e "
                "ambientes selvagens."
            ),
            agent=agent,
            expected_output="Análise ambiental completa."
        )

    def create_final_report(self, agent):
        return Task(
            description="RELATÓRIO FINAL — Síntese completa das análises.",
            agent=agent,
            expected_output="Relatório final completo."
        )
