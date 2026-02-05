from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import TavilySearchTool
from crewai_tools.adapters.enterprise_adapter import get_enterprise_api_base_url
from mpmath.libmp import dps_to_prec
from pydantic import BaseModel, Field
from .tools.push_tool import HerramientaNotificacionPush
from crewai.memory import LongTermMemory, ShortTermMemory, EntityMemory
from crewai.memory.storage.rag_storage import RAGStorage
from crewai.memory.storage.ltm_sqlite_storage import LTMSQLiteStorage
from typing import List
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

class EmpresaTendencia(BaseModel):
    """Una empresa que está en las noticias y generando atención"""
    nombre: str = Field(description="Nombre de la empresa")
    ticker: str = Field(description="Símbolo bursátil de la empresa")
    motivo: str = Field(description="Razón por la cual esta empresa está en tendencia en las noticias")

class ListaEmpresaTendencia(EmpresaTendencia):
    """Lista de múltiples empresas en tendencia que aparecen en las noticias"""
    empresas: List[EmpresaTendencia] = Field(description="Lista de empresas en tendencia en las noticias")

class InvestigacionEmpresaTendencia(BaseModel):
    """Investigación detallada sobre una empresa en tendencia"""
    nombre: str = Field(description="Nombre de la empresa")
    posicion_mercado: str = Field(description="Posición actual en el mercado y análisis competitivo")
    perspectiva_futura: str = Field(description="Perspectivas futuras y potencial de crecimiento")
    potencial_inversion: str = Field(description="Potencial de inversión e idoneidad para invertir")

class ListaInvestigacionEmpresaTendencia(BaseModel):
    """Lista de investigaciones detalladas sobre todas las empresas en tendencia"""
    investigaciones: List[InvestigacionEmpresaTendencia] \
        = Field(description="Investigación compleeta de todas las empresas en tendencia")

# Initialize the tool
tavily_tool = TavilySearchTool()

@CrewBase
class Stocks():
    """Stocks crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended

    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools

    @agent
    def buscador_tendencia_empresarial(self) -> Agent:
        return Agent(
            config=self.agents_config['buscador_tendencia_empresarial'], # type: ignore[index]
            memory=True,
            tools=[TavilySearchTool()]
        )

    @agent
    def investigador_financiero(self) -> Agent:
        return Agent(
            config=self.agents_config['investigador_financiero'], # type: ignore[index]
            tools=[TavilySearchTool()]
        )

    @agent
    def selector_de_acciones(self) -> Agent:
        return Agent(
            config=self.agents_config['selector_de_acciones'], # type:ignore[index]
            tools=[HerramientaNotificacionPush()],
            memory=True
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def encontrar_tendencia_empresas(self) -> Task:
        return Task(
            config=self.tasks_config['encontrar_tendencia_empresas'], # type: ignore[index]
            output_pydantic=ListaEmpresaTendencia,
        )

    @task
    def investigar_tendencia_empresas(self) -> Task:
        return Task(
            config=self.tasks_config['investigar_tendencia_empresas'], # type: ignore[index]
            output_pydantic=ListaInvestigacionEmpresaTendencia,
        )

    @task
    def elegir_mejor_empresa(self) -> Task:
        return Task(
            config=self.tasks_config['elegir_mejor_empresa'], # type: ignore[index]
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Stocks crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge
        gerente = Agent(
            config=self.agents_config['gerente'], # type: ignore[index]
            allow_delegation=True
        )

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.hierarchical,
            verbose=True,
            manager_agent=gerente,
            memory=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/

            long_term_memory=LongTermMemory(
                storage=LTMSQLiteStorage(
                    db_path="./memory/long_term_memory_storage.db",
                )
            ),
            short_term_memory=ShortTermMemory(
                storage=RAGStorage(
                    embedder_config={
                        "provider": "openai",
                        "config": {
                            "model_name": "text-embedding-3-small"
                        }
                    },
                    type="short_term",
                    path="./memory/",
                )
            ),
            entity_memory=EntityMemory(
                storage=RAGStorage(
                    embedder_config={
                        "provider": "openai",
                        "config": {
                            "model_name": "text-embedding-3-small"
                        }
                    },
                    type="short_term",
                    path="./memory/",
                )
            ),

        )
