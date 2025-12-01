from prompts.templates import PromptTemplates

class PeerReviewStage:
    def __init__(self, models):
        self.models = models
        self.prompt_template = PromptTemplates.PEER_REVIEW
    
    def review(self, user_prompt, first_opinions):
        reviews = {}
        
        # Create anonymous answer list
        answers_list = list(first_opinions.values())
        anonymous_answers = ""
        
        for i, ans in enumerate(answers_list):
            anonymous_answers += f"\\n\\nAnswer {i+1}:\\n{ans}\\n"
        
        # Each model reviews anonymously
        for model_name, model in self.models.items():
            formatted = self.prompt_template.format(
                prompt=user_prompt,
                answers=anonymous_answers
            )
            
            try:
                res = model.invoke(formatted)
                content = res.content if hasattr(res, "content") else str(res)
                reviews[model_name] = content
            except Exception as e:
                reviews[model_name] = f"ERROR: {e}"
        
        return reviews