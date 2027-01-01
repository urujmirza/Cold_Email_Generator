import streamlit as st
from urllib.parse import urlparse
from langchain_community.document_loaders import WebBaseLoader

from chains import Chain
from portfolio import Portfolio
from utils import clean_text


def create_streamlit_app(llm, portfolio, clean_text):

    st.title("📧 AI Cold Email Generator")

    st.write(
        "Generate personalized cold emails using AI "
        "and semantic portfolio retrieval."
    )

    st.sidebar.header("Sender Information")

    sender_name = st.sidebar.text_input(
        "Sender Name", value="Alex"
    )

    company_name = st.sidebar.text_input(
        "Company Name", value="AI Solutions"
    )

    sender_role = st.sidebar.text_input(
        "Designation",
        value="Business Development Executive"
    )

    st.caption(
        "Default sender details and portfolio links "
        "are for demonstration purposes."
    )

    url_input = st.text_input(
        "Enter Job Posting URL",
        placeholder="https://company.com/careers/job"
    )

    submit_button = st.button(
        "Generate Cold Email", type="primary"
    )

    if submit_button:

        st.session_state["results"] = []

        parsed_url = urlparse(url_input.strip())

        if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
            st.warning("Please enter a valid job posting URL.")
            return

        try:

            with st.spinner("Analyzing job posting..."):

                loader = WebBaseLoader([url_input.strip()])
                documents = loader.load()

                data = clean_text(
                    " ".join(doc.page_content for doc in documents)
                )

                if not data:
                    st.warning("No website content could be extracted.")
                    return

                portfolio.load_portfolio()

                jobs = llm.extract_jobs(data)

                if not jobs:
                    st.warning("No job postings were found.")
                    return

                results = []

                for job in jobs:

                    if not isinstance(job, dict):
                        continue

                    skills = job.get("skills") or []

                    links = portfolio.query_links(skills)

                    email = llm.write_mail(
                        job,
                        links,
                        sender_name=sender_name,
                        company_name=company_name,
                        sender_role=sender_role
                    )

                    results.append({
                        "job": job,
                        "links": links,
                        "email": email
                    })

                st.session_state["results"] = results

        except Exception as e:
            st.error(f"An error occurred: {e}")

    results = st.session_state.get("results", [])

    if results:

        st.success("Cold email generated successfully!")

        for i, result in enumerate(results):

            job = result["job"]
            links = result["links"]
            email = result["email"]

            st.divider()

            st.subheader(
                job.get("role") or "Job Opportunity"
            )

            with st.expander("Extracted Job Details"):
                st.json(job)

            with st.expander("Retrieved Portfolio Links"):

                if links:
                    for link in links:
                        st.write(link)
                else:
                    st.write("No relevant links found.")

            st.subheader("Generated Cold Email")

            st.code(email, language="markdown")

            st.caption(
                "Review generated claims and verify portfolio "
                "links before sending."
            )

            st.download_button(
                label="Download Email",
                data=email,
                file_name=f"cold_email_{i+1}.txt",
                mime="text/plain",
                key=f"download_{i}"
            )


if __name__ == "__main__":

    st.set_page_config(
        layout="wide",
        page_title="AI Cold Email Generator",
        page_icon="📧"
    )

    chain = Chain()
    portfolio = Portfolio()

    create_streamlit_app(chain, portfolio, clean_text)

