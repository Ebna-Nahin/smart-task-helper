# Simple AI Prompt & Workflow Organizer
# Created to streamline daily development and bookkeeping tasks

def generate_prompt(task_type, details):
    templates = {
        "code": f"Act as a senior developer. Help me debug and optimize: {details}",
        "data": f"Analyze the following financial/transaction data and summarize key insights: {details}",
        "general": f"Provide a structured, step-by-step solution for: {details}"
    }
    return templates.get(task_type, templates["general"])

if __name__ == "__main__":
    sample = generate_prompt("code", "Python API integration script")
    print("Generated Prompt:\n", sample)
