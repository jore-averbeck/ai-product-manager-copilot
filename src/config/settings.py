from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.core import Settings

# 🧠 LLM (Generation)
Settings.llm = Ollama(
    model="mistral:7b",
    request_timeout=300,
    temperature=0.1
)

# 🔍 EMBEDDINGS (WICHTIG!)
Settings.embed_model = OllamaEmbedding(
    model_name="nomic-embed-text"
)