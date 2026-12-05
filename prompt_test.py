from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)



#Shot prompting means including examples in a prompt to guide the model's response. 
# There are three main approaches: 
# Zero-shot prompting gives no examples, just an instruction.
prompt = """

""" 
# One-shot prompting provides a single example to guide the response.
#  Few-shot prompting includes multiple examples to provide more context and, 
# improve the model's understanding of the desired output.

