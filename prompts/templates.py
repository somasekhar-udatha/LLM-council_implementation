from langchain_core.prompts import PromptTemplate

class PromptTemplates:
    FIRST_OPINION = PromptTemplate(
        input_variables=["prompt"],
        template="""
You are an independent AI council member.

User Question:
{prompt}

Provide your best, accurate, clear response.
"""
    )
    
    PEER_REVIEW = PromptTemplate(
        input_variables=["prompt", "answers"],
        template="""
You are a peer-review AI. Review the following answers anonymously.

User Question:
{prompt}

Answers:
{answers}

For each answer, rate from 1 to 10:
- Accuracy
- Reasoning quality
- Clarity

Then identify the best answer and explain why.

Return plain text (no JSON).
"""
    )
    
    CHAIRMAN = PromptTemplate(
        input_variables=["prompt", "answers", "reviews"],
        template="""
You are the CHAIRMAN AI of the LLM Council.

Your responsibilities:
1. Understand the user's question
2. Analyze all council answers
3. Consider all peer reviews
4. Produce the single best final answer—
   accurate, concise, logical, and deeply reasoned.
   Avoid hallucinations.

User Question:
{prompt}

Council Answers:
{answers}

Peer Reviews:
{reviews}

Now provide the final answer:
"""
    )
