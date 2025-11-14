# vLLM Inference Script

A simple CLI tool for running vLLM inference with any model.


Check that a model works with vllm by doing this:

```bash
wget -nc https://raw.githubusercontent.com/geoalgo/checkvllm/refs/heads/main/vllm_inference.py && python vllm_inference.py --model "meta-llama/Llama-3.1-8B-Instruct"
```

Assumes that `vllm` is installed.

## Output

The script will display:
- ✅ Success message with number of outputs and runtime
- 📝 All prompts and their generated completions
- 🚀 Total execution time

Example output:
```
Loading model: meta-llama/Llama-3.1-8B-Instruct

✅ Success! Generated 4 outputs in 12.34 seconds

================================================================================
OUTPUTS:
================================================================================

[1] Prompt: Hello, my name is
    Generated: John and I am a software engineer...

[2] Prompt: The president of the United States is
    Generated: the head of state and government...

...

================================================================================
🚀 Total runtime: 12.34 seconds
================================================================================
```
