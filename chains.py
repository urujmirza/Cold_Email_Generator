import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException
from dotenv import load_dotenv

load_dotenv()

class Chain:

    def __init__(self):
        self.llm = ChatGroq(
            temperature=0,
            groq_api_key=os.getenv("GROQ_API_KEY"),
            model_name="openai/gpt-oss-120b"
        )

    def extract_jobs(self, cleaned_text):

        prompt_extract = PromptTemplate.from_template(
            """
            ### SCRAPED WEBSITE TEXT:
            {page_data}

            ### INSTRUCTIONS:
            Extract job postings from the provided text.

            Return a JSON array containing:
            - role
            - experience
            - skills
            - description

            Use only the available information.
            Do not invent job requirements.
            Use null for missing information.
            Ignore navigation and irrelevant content.
            If no job postings exist, return an empty array.

            Return only valid JSON without a preamble.
            """
        )

        chain_extract = prompt_extract | self.llm

        res = chain_extract.invoke({
            "page_data": cleaned_text
        })

        try:
            json_parser = JsonOutputParser()
            res = json_parser.parse(res.content)

        except OutputParserException as e:
            raise OutputParserException(
                "Unable to parse job information."
            ) from e

        return res if isinstance(res, list) else [res]

    def write_mail(
        self,
        job,
        links,
        sender_name="Alex",
        company_name="AI Solutions",
        sender_role="Business Development Executive"
    ):

        prompt_email = PromptTemplate.from_template(
            """
            ### JOB DESCRIPTION:
            {job_description}

            ### SENDER INFORMATION:
            Name: {sender_name}
            Company: {company_name}
            Designation: {sender_role}

            ### PORTFOLIO LINKS:
            {link_list}

            ### INSTRUCTIONS:
            Generate a professional and personalized
            cold email offering AI and software
            consulting services.

            Address the client's specific requirements.
            Include only relevant portfolio links.
            Do not invent achievements, capabilities,
            client experience or contact information.
            Do not present example.com links as verified
            business projects.
            Describe proposed solutions rather than
            claiming unverified past experience.

            Include a subject line and a clear
            call to action.

            Keep the email concise and professional.
            Return only the email without a preamble.
            """
        )

        chain_email = prompt_email | self.llm

        res = chain_email.invoke({
            "job_description": str(job),
            "link_list": links,
            "sender_name": sender_name,
            "company_name": company_name,
            "sender_role": sender_role
        })

        return res.content

