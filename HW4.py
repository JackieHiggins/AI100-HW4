from google import genai

client = genai.Client(api_key="API_KEY")


test_prompts = [
    "Explain the concept of 'LLMs at scale'' in two sentences.'",
    "write python code to reverse a linked list",
    "What is faster: using an LLM through code or through a web interface? Explain why.",
]

def run_experiment(prompts):
    for i, prompt in enumerate(prompts, 1):
        print(f"Input: {prompt}")
        
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=prompt
        )
        
        print(f"Output:\n{response.text}\n")

if __name__ == "__main__":
    run_experiment(test_prompts)