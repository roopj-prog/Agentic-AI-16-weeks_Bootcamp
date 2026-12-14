# Week 1, Day 2: Variables, f-strings, and reusable functions

def build_agent_prompt(role: str, sample_name: str, purity: float) -> str:
    is_passing = purity >= 95.0
    prompt = (
        f"You are an expert {role}.\n"
        f"Sample Analyzed: {sample_name}\n"
        f"Measured Purity: {purity}%\n"
        f"Meets Release Spec (>=95%): {is_passing}\n"
        f"Task: Recommend the next analytical step."
    )
    return prompt

# Call the function and print the formatted prompt
result = build_agent_prompt(
    role="Analytical Chemist",
    sample_name="Peptide Analog B-04",
    purity=96.4
)
print(result)

# Call the function and print the formatted prompt
result = build_agent_prompt(
    role="Analytical Chemist",
    sample_name="Peptide Analog B-04",
    purity=91.2
)
print(result)