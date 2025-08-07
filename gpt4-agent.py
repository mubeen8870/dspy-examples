import os 
import dspy

openai_key = os.getenv("OPENAI_API_KEY")
language_model = dspy.LM("openai/gpt-4o", openai_key)

dspy.configure (lm=language_model)

class HelloWorld (dspy.Predict):
    def __init__ (self):
        super().__init__("name -> message")
    def forward 