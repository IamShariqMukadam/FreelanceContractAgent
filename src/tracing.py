from langfuse import Langfuse
import os

langfuse = Langfuse(
    public_key=os.environ.get("pk-lf-bad44570-3672-44d9-a78d-84128596244e"),
    secret_key=os.environ.get("sk-lf-ee244293-4b36-4ce0-8ec2-fc3d46e3e5d6"),
    host="https://cloud.langfuse.com"
)

def trace_agent_call(agent_name, input_data, output_data):
    trace = langfuse.trace(name=agent_name)
    trace.span(name=f"{agent_name}_call", input=input_data, output=output_data)
    langfuse.flush()