import os
from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	SerperDevTool
)
from crewai_tools import CrewaiEnterpriseTools
from .tools.txt2pdf_tool import Txt2PdfTool
from .tools.txt2pdf_tool import Txt2PdfTool  # Import your custom tool


@CrewBase
class GrantDiscoveryAnalysisSystemCrew:
    """GrantDiscoveryAnalysisSystem crew"""

    
    @agent
    def grant_research_specialist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["grant_research_specialist"],
            tools=[
				SerperDevTool()
            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def grant_report_analyst(self) -> Agent:
        
        return Agent(
            config=self.agents_config["grant_report_analyst"],
            tools=[

            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def grant_cover_letter_specialist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["grant_cover_letter_specialist"],
            tools=[

            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def google_drive_document_manager(self) -> Agent:
        enterprise_actions_tool = CrewaiEnterpriseTools(
            actions_list=[
                
                "google_drive_save_file",
                
            ],
        )
        
        return Agent(
            config=self.agents_config["google_drive_document_manager"],
            tools=[
				*enterprise_actions_tool
            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def grant_pdf_generator(self) -> Agent:
        enterprise_actions_tool = CrewaiEnterpriseTools(
            actions_list=[
                
                "google_drive_save_file",
                
            ],
        )
        
        return Agent(
            config=self.agents_config["grant_pdf_generator"],
            tools=[
				*enterprise_actions_tool,
                Txt2PdfTool()  # Add the custom txt2pdf tool here
            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    

    
    @task
    def search_available_grants(self) -> Task:
        return Task(
            config=self.tasks_config["search_available_grants"],
        )
    
    @task
    def generate_comprehensive_grants_report(self) -> Task:
        return Task(
            config=self.tasks_config["generate_comprehensive_grants_report"],
        )
    
    @task
    def generate_grant_cover_letters(self) -> Task:
        return Task(
            config=self.tasks_config["generate_grant_cover_letters"],
        )
    
    @task
    def convert_cover_letters_to_pdf_and_upload(self) -> Task:
        return Task(
            config=self.tasks_config["convert_cover_letters_to_pdf_and_upload"],
        )
    
    @task
    def upload_grants_report_to_google_drive(self) -> Task:
        return Task(
            config=self.tasks_config["upload_grants_report_to_google_drive"],
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the GrantDiscoveryAnalysisSystem crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )