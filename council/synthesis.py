from prompts.templates import PromptTemplates
from config.settings import settings

class SynthesisStage:
    def __init__(self, models):
        self.models = models
        self.chairman = models[settings.CHAIRMAN]
        self.prompt_template = PromptTemplates.CHAIRMAN
    
    def synthesize(self, user_prompt, first_opinions, peer_reviews):
        answers_text = "\\n\\n".join([f"{k}: {v}" for k, v in first_opinions.items()])
        reviews_text = "\\n\\n".join([f"{k}: {v}" for k, v in peer_reviews.items()])
        
        formatted = self.prompt_template.format(
            prompt=user_prompt,
            answers=answers_text,
            reviews=reviews_text
        )
        
        res = self.chairman.invoke(formatted)
        return res.content if hasattr(res, "content") else str(res)