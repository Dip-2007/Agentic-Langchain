from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()


model1 = ChatGoogleGenerativeAI(model = 'gemini-2.5-flash')

model2 = ChatGroq(model="llama-3.3-70b-versatile")

prompt1 = PromptTemplate(
  template= 'Generate the short and the simples but best notes from the following text \n  {text}',
  input_variables=['text']
)

prompt2 = PromptTemplate(
  template='Genarate 5 Short Question Answers from the following text \n {text}',
  input_variables=['text']
)

prompt3 = PromptTemplate(
  template='merge the provided notes and the quiz into the single doc \n notes --> {notes},quiz-->{quiz}',
  input_variables=['notes','quiz']
)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
  'notes': prompt1 | model1 | parser,
  'quiz': prompt2 | model2 | parser
})

merged_chain = prompt3 | model1 | parser 

chain = parallel_chain | merged_chain


text = """The future of Artificial Intelligence (AI) is characterized by limitless potential to revolutionize key sectors such as healthcare, education, and transportation.  AI is expected to detect diseases earlier, provide personalized learning plans, and enhance safety and efficiency in daily life through automation and smart systems. 

However, this future also presents significant challenges, including concerns over data privacy, ethical issues, and job displacement due to automation.  To ensure a prosperous future, society must focus on responsible development, establishing clear rules for fairness and safety while fostering a harmonious collaboration between human creativity and machine intelligence"""

result = chain.invoke({'text':text})
print(result)
# orr

# finalchain = parallel_chain | prompt3 | model1 | parser 

