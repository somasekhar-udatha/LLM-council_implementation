from prompts.templates import PromptTemplates

class FirstOpinionStage:
    def __init__(self, models):
        self.models = models
        self.prompt_template = PromptTemplates.FIRST_OPINION
    
    def get_opinions(self, user_prompt):
        results = {}
        
        for name, model in self.models.items():
            formatted = self.prompt_template.format(prompt=user_prompt)
            
            try:
                res = model.invoke(formatted)
                results[name] = res.content if hasattr(res, "content") else str(res)
            except Exception as e:
                results[name] = f"ERROR: {e}"
        
        return results