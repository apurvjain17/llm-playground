from mlx_lm import load, generate

model_id = 'lmstudio-community/DeepSeek-R1-0528-Qwen3-8B-MLX-4bit'
print(f"Loading {model_id}...")

model, tokenizer = load(model_id)

prompt = """
<|begin_of_text|><|start_header_id|>user<|end_header_id|>
Explain how a Hash Map works to a 5 year old.
<|eot_id|><|start_header_id|>assistant<|end_header_id|>
"""

print("Generating...")
response = generate(
    model,
    tokenizer,
    prompt=prompt,
    max_tokens=200,
    verbose=True 
)

print(response)