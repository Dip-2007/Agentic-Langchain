from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt =PromptTemplate(
  template='Give 5 Different Names of the Country Starting With Letter {letter}',
  input_variables=['letter']
)

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash')

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({'letter':'i'})

# print(result)
chain.get_graph().print_ascii()

