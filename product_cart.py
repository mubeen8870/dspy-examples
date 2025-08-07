import dspy

class ProductCartSummary (dspy.Predict):
    def __init__(self):
        super().__init__(signature = "product_name, cart_items -> summary")

    def forward(self, product_name: str, cart_items: str) -> str:
        return f"You have a {product_name} in card with {cart_items}"


predictor = ProductCartSummary()
response = predictor(product_name= "Cricket Bat", cart_items = "Cricket Kit, Cricket Bag")
print (response)
