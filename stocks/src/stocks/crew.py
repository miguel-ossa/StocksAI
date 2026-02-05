from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import TavilySearchTool
from pydantic import BaseModel, Field
from .tools.push_tool import HerramientaNotificacionPush
from typing import List
import os

# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

os.environ["CREWAI_STORAGE_DIR"] = "./memory"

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
    analisis_fundamentales: str = Field(description="Análisis de fundamentales")
    indicadores: str = Field(description="Indicadores técnicos")
    perspectiva_futura: str = Field(description="Perspectivas futuras y potencial de crecimiento")
    potencial_inversion: str = Field(description="Potencial de inversión e idoneidad para invertir")

class ListaInvestigacionEmpresaTendencia(BaseModel):
    """Lista de investigaciones detalladas sobre todas las empresas en tendencia"""
    investigaciones: List[InvestigacionEmpresaTendencia] \
        = Field(description="Investigación compleeta de todas las empresas en tendencia")

# Initialize the tool
tavily_tool = TavilySearchTool()

@CrewBase
class Stocks:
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
            description="Encuentra 2-3 empresas en tendencia en las noticias",
            expected_output="Instancia de ListaEmpresaTendencia con nombre, ticker y motivo.",
            output_pydantic=ListaEmpresaTendencia,
        )

    @task
    def investigar_tendencia_empresas(self) -> Task:
        return Task(
            config=self.tasks_config['investigar_tendencia_empresas'], # type: ignore[index]
            description="Proporcionar un análisis detallado de cada empresa",
            expected_output="Un informe que contenga análisis detallados de cada empresa.",
            output_pydantic=ListaInvestigacionEmpresaTendencia,
        )

    @task
    def elegir_mejor_empresa(self) -> Task:
        return Task(
            config=self.tasks_config['elegir_mejor_empresa'], # type: ignore[index]
            description="Selecciona la mejor empresa para invertir",
            expected_output="La empresa elegida y las razones de su elección",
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
        )
