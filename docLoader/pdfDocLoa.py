from langchain_community.document_loaders import PyPDFLoader

loader =PyPDFLoader('F24CE274_DipCharhate_Resume.pdf')

docs= loader.load()

print(len(docs))