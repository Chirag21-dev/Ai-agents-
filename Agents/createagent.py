from langchain_openai import ChatOpenAI
from langchain.agents import create_tool_calling_agent

llm = ChatOpenAI(model="gpt-4.1")

chain = prompt | llm
logs = extract_errors.invoke("application.log")

response = chain.invoke({
    "logs": logs
})

print(response.content)

tools = [extract_errors]

agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)
