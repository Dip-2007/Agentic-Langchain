from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint

from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
  repo_id= "Qwen/Qwen3-32B",
  task = "text-generation"
)

model = ChatHuggingFace(llm=llm)
result = model.invoke("who is the cm of maharashtra")

print(result.content)
