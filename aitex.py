from transformers import pipeline
generator = pipeline("text-generation", model="gpt2")
print(generator("Le futur de l'IA est", max_length=50))
