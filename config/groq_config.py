class DummyLLM:
    def run(self, text):
        return f"Resposta simulada do modelo: {text}"

llm = DummyLLM()
