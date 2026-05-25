import os
from dotenv import load_dotenv
import warnings

warnings.simplefilter("ignore", UserWarning)

from crewai import Agent, Crew, Process, Task, LLM
from crewai_tools import FirecrawlScrapeWebsiteTool


load_dotenv()


from crewai import LLM

llm = LLM(
    model="ollama/qwen2.5:1.5b",
    base_url="http://localhost:11434"
)

scrape_tool = FirecrawlScrapeWebsiteTool()

tools = [scrape_tool]
blog_scrapper = Agent(
    role="Web Content Researcher",
    goal="Extract blog content accurately",
    backstory="Expert in extracting and understanding blog content.",
    llm=llm,
    tools=tools,
    verbose=False,
    allow_delegation=False,
)
blog_summarizer = Agent(
    role="Content Analyst",
    goal="Create concise summaries",
    backstory="Expert in summarizing articles and blogs.",
    llm=llm,
    verbose=False,
    allow_delegation=False,
)
def scrape_blog_task(url):

    return Task(

        description=f"""
        Scrape the complete blog content from:

        {url}

        Extract:
        - title
        - headings
        - main article content
        - important insights

        Ignore:
        - ads
        - footer
        - navigation menus
        """,

        expected_output="""
        Full cleaned blog content in readable markdown format.
        """,

        agent=blog_scrapper
    )

def summarize_blog_task(scrape_task):

    return Task(

        description="""
        Read the blog content provided by the previous task.

        Create a concise and informative summary including:
        - Main topic
        - Important announcements
        - Key insights
        - Final takeaway

        Keep the summary simple and clear.
        """,

        expected_output="""
        A detailed summary of the blog in around 100-150 words.
        """,

        agent=blog_summarizer,

        context=[scrape_task]
    )

def create_blog_summary_crew(url):

    scrape_task = scrape_blog_task(url)

    summary_task = summarize_blog_task(scrape_task)

    crew = Crew(
    agents=[blog_scrapper, blog_summarizer],
    tasks=[scrape_task, summary_task],
    process=Process.sequential,
    verbose=False
)

    return crew

def summarize_blog(url):

    crew = create_blog_summary_crew(url)

    result = crew.kickoff()

    final_summary = result.tasks_output[-1].raw

    return final_summary