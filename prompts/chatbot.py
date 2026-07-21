from langchain_core.messages import content
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash', temperature=0)

chat_history = [
  SystemMessage(content='You Are A Very Knowledgeble and good assistance')
]
while True:
  user_input = input('you: ')
  chat_history.append(HumanMessage(content=user_input))
  if user_input=='exit':
    break
  result =  model.invoke(chat_history)
  chat_history.append(AIMessage(content=result.text))
  print('ai:',result.text)

print(chat_history)
