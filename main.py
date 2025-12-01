from config.settings import settings
from models.llm_factory import LLMFactory
from council.first_opinion import FirstOpinionStage
from council.peer_review import PeerReviewStage
from council.synthesis import SynthesisStage
from utils.helpers import print_section, print_stage_results

class LLMCouncil:
    def __init__(self):
        settings.validate()
        self.models = LLMFactory.create_all_models()
        self.first_opinion_stage = FirstOpinionStage(self.models)
        self.peer_review_stage = PeerReviewStage(self.models)
        self.synthesis_stage = SynthesisStage(self.models)
    
    def run(self, user_prompt, verbose=True):
        # Stage 1: First Opinions
        if verbose:
            print_section("STAGE 1 — FIRST OPINIONS")
        
        first_opinions = self.first_opinion_stage.get_opinions(user_prompt)
        
        if verbose:
            print_stage_results("First Opinions", first_opinions, "FIRST OPINION FROM")
        
        # Stage 2: Peer Reviews
        if verbose:
            print_section("STAGE 2 — PEER REVIEWS")
        
        peer_reviews = self.peer_review_stage.review(user_prompt, first_opinions)
        
        if verbose:
            print_stage_results("Peer Reviews", peer_reviews, "PEER REVIEW BY")
        
        # Stage 3: Chairman Synthesis
        if verbose:
            print_section("STAGE 3 — CHAIRMAN SYNTHESIS")
        
        final_answer = self.synthesis_stage.synthesize(user_prompt, first_opinions, peer_reviews)
        
        if verbose:
            print("##### FINAL CHAIRMAN ANSWER #####\\n")
            print(final_answer)
        
        return {
            "first_opinions": first_opinions,
            "peer_reviews": peer_reviews,
            "final_answer": final_answer
        }

def main():
    council = LLMCouncil()
    
    user_question = "Explain Docker in 4 lines and also provide a simple dockerfile"
    
    response = council.run(user_question, verbose=True)
    
    return response

if __name__ == "__main__":
    result = main()
    print("="*60)
    print("FINAL ANSWER:")
    print("="*60)
    print(result["final_answer"])