from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

article = """
Artificial intelligence is transforming industries such as healthcare,
finance, and education. Companies are investing heavily in machine
learning technologies to automate tasks and improve decision making.
Researchers continue to develop new algorithms to make AI systems
more efficient and accurate.
"""

prompt = "Write a short summary of the following article:\n\n" + article + "\n\nSummary:"

result = generator(prompt, max_length=120, num_return_sequences=1)

print("\nOriginal Article:\n")
print(article)

print("\nSummary:\n")
print(result[0]['generated_text'])