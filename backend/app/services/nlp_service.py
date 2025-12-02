import logging
from sentence_transformers import SentenceTransformer
from .kb import Kb
from ..utils.text import simple_cleanup


class NlpService:
    def __init__(self, model_name: str, kb_path: str):
        logging.info(f"Loading embedding model: {model_name}")
        self.model = SentenceTransformer(model_name)
        self.kb = Kb(kb_path, self.model)

    async def handle_text(self, text: str, user_id: str = "unknown"):
        cleaned = simple_cleanup(text)
        result = self.kb.search(cleaned)

        if result is None:
            return "Sorry, I don't have information about that yet."

        return result["answer"]
