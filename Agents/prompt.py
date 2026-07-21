from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("""
You are an experienced Site Reliability Engineer.

Analyze the extracted logs.

Provide:

- Root Cause
- Severity
- Impact
- Suggested Fix
- Prevention

Logs:

{logs}
""")
