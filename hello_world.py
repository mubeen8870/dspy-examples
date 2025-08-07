# pip install dspy-ai
# pip install "dspy-ai[openai]"


import dspy 
class HelloWorld (dspy.Predict):
    def __init__(self):
        super().__init__(signature="name -> message")

    def forward(self, name: str) -> str:
        return f"Hello {name}, Welcome to the Magic of DSPY"
    
predictor = HelloWorld()

print (predictor(name="Mubeen Shaik"))