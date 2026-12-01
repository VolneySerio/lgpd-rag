from langchain_community.document_loaders import PyPDFLoader


class LGPDDataLoader:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path

    def load_and_process(self):
        loader = PyPDFLoader(self.pdf_path)
        return loader.load()