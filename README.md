# llm-playground

This is a repository I am working to build my own personal understanding of the way how I as a user can download models and run them on my Macbook.

## filter_models.py

This is a very simple script to list all the models published available in huggingface. I have added a personal filter call mlx to identify the models that can speak the native language to Apple M series chips and bypass the translation layer.

Pytorch with mps translates all instructions from CUDA to apple silicon native language.

## mlx-lm command

python3 -m mlx_lm.lora \
  --model lmstudio-community/DeepSeek-R1-0528-Qwen3-8B-MLX-4bit \
  --train \
  --data ./mlx_data \
  --iters 500 \
  --batch-size 1 \
  --grad-checkpoint

python3 -m mlx_lm.lora \  --model mlx-community/Llama-3.2-1B-Instruct-4bit \             
  --train \
  --data ./mlx_data \
  --iters 1 \
  --batch-size 1 \
  --grad-checkpoint

### On the fly inference -

python -m mlx_lm.generate --model [Base_Model] --adapter-path ./adapters --prompt "Your Question"

### Fusing Permanent Mode 

python -m mlx_lm.fuse --model [Base_Model] --save-path ./my_final_model