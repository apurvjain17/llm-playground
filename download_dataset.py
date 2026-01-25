from datasets import load_dataset
import os

dataset_name = "Prarabdha/indian-legal-supervised-fine-tuning-data"
ds = load_dataset(dataset_name)

data_dir = 'mlx_data'
os.makedirs(data_dir, exist_ok=True)

def save_to_jsonl(split_data, filename):
    with open(os.path.join(data_dir, filename), 'w') as f:
        for entry in split_data:
            full_text = f"Context: {entry['context']}\nQuestion: {entry['question']}\nResponse: {entry['response']}"
            import json
            f.write(json.dumps({"text": full_text}) + "\n")


# Save your splits
save_to_jsonl(ds['train'], "train.jsonl")
# If the dataset doesn't have a 'validation' split, use a slice of train
save_to_jsonl(ds['train'].select(range(100)), "valid.jsonl") 

print(f"Data ready in {data_dir}/")