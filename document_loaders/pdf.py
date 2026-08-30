from langchain_community.document_loaders import PyPDFLoader

data = PyPDFLoader("python_notes.pdf")

docs = data.load()
