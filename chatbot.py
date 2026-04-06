def get_response(user_message):
    text = user_message.lower()

    if "gene expression" in text:
        return "Gene expression is the process of using information in a gene to make RNA or protein."

    if "upregulated" in text or "downregulated" in text:
        return "Upregulated means a gene is more active than usual. Downregulated means it is less active."

    if "microarray" in text:
        return "A microarray is a lab tool used to measure the activity of many genes at once."

    if "fold change" in text:
        return "Fold change compares gene expression between two conditions."

    return "I am a bioinformatics study buddy. Try asking about gene expression, microarrays, fold change, or upregulated genes."


import gradio as gr

def respond(message, history):
    """Gradio expects this function for ChatInterface."""
    return get_response(message)

# Create the chatbot interface
demo = gr.ChatInterface(
    fn=respond,
    title="🧬 BioExpression Buddy",
    description="A beginner-friendly chatbot that explains gene expression concepts from bioinformatics studies."
)

if __name__ == "__main__":
    demo.launch()
