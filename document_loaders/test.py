from langchain_community.document_loaders import TextLoader

data = TextLoader(r"D:\Seekhne ka keeda\Gen_AI\Vid-2 RAG project\document_loaders\notes.txt")

docs = data.load()
print(docs[0])