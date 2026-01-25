from huggingface_hub import HfApi

def list_mlx_models():
    api = HfApi()
    
    # We filter for:
    # 1. Library = mlx (Must work on Mac)
    # 2. Search term = "4bit" (Must fit in your RAM)
    print("Fetching top MLX models (4-bit quantized)...")
    
    models = api.list_models(
        filter="mlx",
        search="4bit", 
        sort="downloads",
        direction=-1, # Descending (High to Low)
        limit=200
    )

    print(f"{'DOWNLOADS':<12} | {'MODEL ID'}")
    print("-" * 60)
    
    for model in models:
        print(f"{model.downloads:<12} | {model.modelId}")

if __name__ == "__main__":
    list_mlx_models()