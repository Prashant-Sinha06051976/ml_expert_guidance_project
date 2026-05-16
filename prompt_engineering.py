def build_prompt(user_question, category):
    prompt = f"""
You are an expert consultant.

TASK:
Provide a detailed, professional, and structured solution.

USER QUESTION:
{user_question}

CATEGORY:
{category}

INSTRUCTIONS:
1. Explain the concept clearly.
2. Provide implementation steps.
3. Give best practices.
4. Suggest tools and technologies.
5. Mention common mistakes to avoid.
6. Suggest learning resources.
7. Generate production-level recommendations.

OUTPUT FORMAT:
- Introduction
- Step-by-Step Guidance
- Recommended Tools
- Risks & Best Practices
- Final Recommendation
"""
    return prompt