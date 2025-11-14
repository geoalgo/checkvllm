#!/usr/bin/env python3
"""
vLLM inference script with CLI support for model selection.
"""

import argparse
import time
from vllm import LLM


def main():
    parser = argparse.ArgumentParser(
        description="Run vLLM inference with a specified model"
    )
    parser.add_argument(
        "--model",
        type=str,
        required=True,
        help="Model name or path (e.g., 'meta-llama/Llama-3.1-8B-Instruct')",
    )
    
    args = parser.parse_args()
    
    prompts = [
        "Hello, my name is",
        "The president of the United States is",
        "The capital of France is",
        "The future of AI is",
    ]
    
    print(f"Loading model: {args.model}")
    start_time = time.time()
    
    # Initialize the model
    llm = LLM(model=args.model)
    
    # Generate outputs
    outputs = llm.generate(prompts)
    
    end_time = time.time()
    runtime = end_time - start_time
    
    # Print success message with emoji
    print(f"\n✅ Success! Generated {len(outputs)} outputs in {runtime:.2f} seconds\n")
    
    # Print the outputs
    print("=" * 80)
    print("OUTPUTS:")
    print("=" * 80)
    for i, output in enumerate(outputs, 1):
        prompt = output.prompt
        generated_text = output.outputs[0].text
        print(f"\n[{i}] Prompt: {prompt}")
        print(f"    Generated: {generated_text}")
    
    print("\n" + "=" * 80)
    print(f"🚀 Total runtime: {runtime:.2f} seconds")
    print("=" * 80)


if __name__ == "__main__":
    main()
