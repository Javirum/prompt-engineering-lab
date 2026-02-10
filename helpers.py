import os
from openai import OpenAI
import json
from collections import Counter
import time
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

# Set default model
MODEL = "gpt-4o-mini"

def call_openai(prompt, system_message="You are a helpful assistant.", temperature=0.7, max_tokens=None, seed=None):
    """Helper function to call OpenAI API with specified parameters"""
    try:
        params = {
            "model": MODEL,
            "messages": [
                {"role": "system", "content": system_message},
                {"role": "user", "content": prompt}
            ],
            "temperature": temperature
        }
        
        if max_tokens:
            params["max_tokens"] = max_tokens
        if seed is not None:
            params["seed"] = seed
            
        response = client.chat.completions.create(**params)
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

def display_response(title, response, params=None):
    """Display a response with formatting"""
    print(f"\n{'='*60}")
    print(f"📝 {title}")
    if params:
        print(f"Parameters: {params}")
    print(f"{'='*60}")
    print(response)
    print(f"{'='*60}\n")

def count_tokens_approx(text):
    """Approximate token count (roughly 4 characters per token)"""
    return len(text) // 4

def run_prompt_multiple_times(prompt, prompt_name, num_runs=15):
    """Run a prompt multiple times and collect responses"""
    print(f"\n{'='*80}")
    print(f"Running '{prompt_name}' {num_runs} times...")
    print(f"{'='*80}\n")

    responses = []
    for i in range(num_runs):
        print(f"Run {i+1}/{num_runs}...", end=" ")
        result = call_openai(prompt)
        responses.append(result)
        print("✓")

    return responses

def analyze_responses(responses, prompt_name):
    """Analyze responses for consistency and patterns"""
    print(f"\n{'='*80}")
    print(f"ANALYSIS FOR: {prompt_name}")
    print(f"{'='*80}\n")

    # Calculate uniqueness
    unique_responses = len(set(responses))
    total_responses = len(responses)
    consistency_percentage = ((total_responses - unique_responses + 1) / total_responses) * 100

    # Count response patterns
    response_counts = Counter(responses)

    # Analyze response lengths
    lengths = [len(response) for response in responses]
    avg_length = sum(lengths) / len(lengths)
    min_length = min(lengths)
    max_length = max(lengths)

    print(f"📊 METRICS:")
    print(f"  • Total runs: {total_responses}")
    print(f"  • Unique responses: {unique_responses}")
    print(f"  • Consistency: {consistency_percentage:.1f}%")
    print(f"  • Avg response length: {avg_length:.0f} characters")
    print(f"  • Length range: {min_length} - {max_length} characters")

    print(f"\n📋 RESPONSE FREQUENCY:")
    for response, count in response_counts.most_common():
        print(f"  • [{count}x] {response[:100]}{'...' if len(response) > 100 else ''}")

    print(f"\n📝 ALL RESPONSES:")
    for i, response in enumerate(responses, 1):
        print(f"  {i}. {response}")

    return {
        'prompt_name': prompt_name,
        'total_runs': total_responses,
        'unique_responses': unique_responses,
        'consistency_percentage': consistency_percentage,
        'avg_length': avg_length,
        'min_length': min_length,
        'max_length': max_length,
        'response_counts': dict(response_counts),
        'all_responses': responses
    }

print("✅ Helper functions loaded!")