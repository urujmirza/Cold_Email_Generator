from pathlib import Path
import pandas as pd
import chromadb
import uuid


BASE_DIR = Path(__file__).resolve().parent


class Portfolio:

    def __init__(self, file_path=None):

        self.file_path = (
            Path(file_path) if file_path
            else BASE_DIR / "resource" / "my_portfolio.csv"
        )

        self.data = pd.read_csv(self.file_path)

        self.chroma_client = chromadb.PersistentClient(
            path=str(BASE_DIR / "vectorstore")
        )

        self.collection = (
            self.chroma_client.get_or_create_collection(
                name="portfolio"
            )
        )

    def load_portfolio(self):

        if not self.collection.count():

            for _, row in self.data.iterrows():

                self.collection.add(
                    documents=[str(row["Techstack"])],
                    metadatas=[{"links": str(row["Links"])}],
                    ids=[str(uuid.uuid4())]
                )

    def query_links(self, skills):

        if isinstance(skills, str):
            skills = [skills]

        if not skills or not self.collection.count():
            return []

        results = self.collection.query(
            query_texts=skills,
            n_results=min(2, self.collection.count())
        ).get("metadatas", [])

        links = list(dict.fromkeys(
            item["links"]
            for group in results
            for item in group
            if item and "links" in item
        ))

        return links
   
