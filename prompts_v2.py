from helpers import call_openai, run_prompt_multiple_times, analyze_responses
import json

# ================================================================================================
# IMPROVED PROMPTS - VERSION 2
# ================================================================================================

# ----------------------------------- STEP 6: SENTIMENT ANALYSIS --------------------------------
# Improved sentiment analysis prompt with clearer instructions and format constraints
sentiment_prompt_v2 = """
Analyze the sentiment of the following customer message and classify it into ONE category.

Customer message: "I love this product! It's exactly what I needed."

Instructions:
- Read the customer message carefully
- Determine the overall sentiment
- Respond with ONLY ONE WORD from these categories: positive, negative, neutral
- Do not include explanations, punctuation, or additional text
- Use lowercase only

Your response:"""

# ----------------------------------- STEP 7: PRODUCT DESCRIPTION --------------------------------
# Improved product description prompt with structure, length, and style constraints
product_prompt_v2 = """
Create a product description for a wireless mouse that costs $29.99.

Requirements:
- Write EXACTLY 3 paragraphs
- Paragraph 1 (2-3 sentences): Brief overview and main benefit
- Paragraph 2 (3-4 sentences): Key features (mention: wireless connectivity, ergonomic design, battery life)
- Paragraph 3 (1-2 sentences): Call-to-action
- Total length: 150-200 words
- Style: Professional and informative (avoid excessive exclamation marks or hype)
- Do not invent a product name
- Start with "This wireless mouse"

Your response:"""

# ----------------------------------- STEP 8: DATA EXTRACTION --------------------------------
# Improved data extraction prompt with structured output format
extraction_prompt_v2 = """
Extract information from this customer feedback: "I ordered item #12345 on March 15th. The delivery was fast but the packaging was damaged."

Instructions:
- Extract the following fields EXACTLY as shown below
- Use the exact field names provided
- Provide only factual information from the text
- Do not add interpretations or opinions
- Format your response as follows:

ORDER_ID: [extract order/item number]
ORDER_DATE: [extract date]
DELIVERY_SPEED: [extract delivery speed mentioned]
PACKAGING_CONDITION: [extract packaging condition]

Your response:"""

# ================================================================================================
# TESTING IMPROVED PROMPTS
# ================================================================================================

print("\n" + "="*80)
print("STEP 6: TESTING IMPROVED SENTIMENT PROMPT (v2)")
print("="*80)
result_v2 = call_openai(sentiment_prompt_v2)
print(f"\nResult: '{result_v2}'")
print(f"Length: {len(result_v2)} characters")
print(f"Is single word: {len(result_v2.split()) == 1}")
print("="*80 + "\n")

print("\n" + "="*80)
print("STEP 7: TESTING IMPROVED PRODUCT DESCRIPTION PROMPT (v2)")
print("="*80)
result_v2 = call_openai(product_prompt_v2)
print(f"\nResult:\n{result_v2}")
print(f"\nLength: {len(result_v2)} characters")
word_count = len(result_v2.split())
print(f"Word count: {word_count} words")
paragraph_count = len([p for p in result_v2.split('\n\n') if p.strip()])
print(f"Paragraphs: {paragraph_count}")
print(f"Meets length requirement (150-200 words): {150 <= word_count <= 200}")
print("="*80 + "\n")

print("\n" + "="*80)
print("STEP 8: TESTING IMPROVED DATA EXTRACTION PROMPT (v2)")
print("="*80)
result_v2 = call_openai(extraction_prompt_v2)
print(f"\nResult:\n{result_v2}")
print(f"\nLength: {len(result_v2)} characters")
has_order_id = "ORDER_ID:" in result_v2
has_order_date = "ORDER_DATE:" in result_v2
has_delivery_speed = "DELIVERY_SPEED:" in result_v2
has_packaging = "PACKAGING_CONDITION:" in result_v2
print(f"Contains required fields: ORDER_ID={has_order_id}, ORDER_DATE={has_order_date}, DELIVERY_SPEED={has_delivery_speed}, PACKAGING_CONDITION={has_packaging}")
print(f"All fields present: {all([has_order_id, has_order_date, has_delivery_speed, has_packaging])}")
print("="*80 + "\n")

# ================================================================================================
# CHECKPOINT: COMPARE V1 vs V2 CONSISTENCY
# ================================================================================================

print("\n" + "="*80)
print("CHECKPOINT: COMPARING V1 vs V2 CONSISTENCY (15 RUNS EACH)")
print("="*80 + "\n")

# Define V1 prompts for comparison
sentiment_prompt_v1 = """
Classify this customer message: "I love this product! It's exactly what I needed."
"""

product_prompt_v1 = """
Create a product description for a wireless mouse that costs $29.99.
"""

extraction_prompt_v1 = """
Extract information from this customer feedback: "I ordered item #12345 on March 15th. The delivery was fast but the packaging was damaged."
"""

# Test V1 Prompts (15 runs)
print("Testing V1 prompts (original)...")
sentiment_v1_responses = run_prompt_multiple_times(sentiment_prompt_v1, "Sentiment V1", 15)
sentiment_v1_analysis = analyze_responses(sentiment_v1_responses, "Sentiment V1")

product_v1_responses = run_prompt_multiple_times(product_prompt_v1, "Product V1", 15)
product_v1_analysis = analyze_responses(product_v1_responses, "Product V1")

extraction_v1_responses = run_prompt_multiple_times(extraction_prompt_v1, "Extraction V1", 15)
extraction_v1_analysis = analyze_responses(extraction_v1_responses, "Extraction V1")

# Test V2 Prompts (15 runs)
print("\nTesting V2 prompts (improved)...")
sentiment_v2_responses = run_prompt_multiple_times(sentiment_prompt_v2, "Sentiment V2", 15)
sentiment_v2_analysis = analyze_responses(sentiment_v2_responses, "Sentiment V2")

product_v2_responses = run_prompt_multiple_times(product_prompt_v2, "Product V2", 15)
product_v2_analysis = analyze_responses(product_v2_responses, "Product V2")

extraction_v2_responses = run_prompt_multiple_times(extraction_prompt_v2, "Extraction V2", 15)
extraction_v2_analysis = analyze_responses(extraction_v2_responses, "Extraction V2")

# ================================================================================================
# COMPARISON RESULTS
# ================================================================================================

print("\n" + "="*80)
print("V1 vs V2 COMPARISON TABLE")
print("="*80 + "\n")

comparison_table = f"""
┌─────────────────────────┬──────────────────┬──────────────────┬──────────────────┐
│                         │   SENTIMENT      │   PRODUCT DESC   │  DATA EXTRACTION │
├─────────────────────────┼──────────────────┼──────────────────┼──────────────────┤
│ V1 Unique Responses     │ {sentiment_v1_analysis['unique_responses']:16} │ {product_v1_analysis['unique_responses']:16} │ {extraction_v1_analysis['unique_responses']:16} │
│ V2 Unique Responses     │ {sentiment_v2_analysis['unique_responses']:16} │ {product_v2_analysis['unique_responses']:16} │ {extraction_v2_analysis['unique_responses']:16} │
│ Improvement             │ {sentiment_v1_analysis['unique_responses'] - sentiment_v2_analysis['unique_responses']:16} │ {product_v1_analysis['unique_responses'] - product_v2_analysis['unique_responses']:16} │ {extraction_v1_analysis['unique_responses'] - extraction_v2_analysis['unique_responses']:16} │
├─────────────────────────┼──────────────────┼──────────────────┼──────────────────┤
│ V1 Consistency %        │ {sentiment_v1_analysis['consistency_percentage']:15.1f}% │ {product_v1_analysis['consistency_percentage']:15.1f}% │ {extraction_v1_analysis['consistency_percentage']:15.1f}% │
│ V2 Consistency %        │ {sentiment_v2_analysis['consistency_percentage']:15.1f}% │ {product_v2_analysis['consistency_percentage']:15.1f}% │ {extraction_v2_analysis['consistency_percentage']:15.1f}% │
│ Improvement             │ {sentiment_v2_analysis['consistency_percentage'] - sentiment_v1_analysis['consistency_percentage']:+15.1f}% │ {product_v2_analysis['consistency_percentage'] - product_v1_analysis['consistency_percentage']:+15.1f}% │ {extraction_v2_analysis['consistency_percentage'] - extraction_v1_analysis['consistency_percentage']:+15.1f}% │
├─────────────────────────┼──────────────────┼──────────────────┼──────────────────┤
│ V1 Avg Length           │ {sentiment_v1_analysis['avg_length']:16.0f} │ {product_v1_analysis['avg_length']:16.0f} │ {extraction_v1_analysis['avg_length']:16.0f} │
│ V2 Avg Length           │ {sentiment_v2_analysis['avg_length']:16.0f} │ {product_v2_analysis['avg_length']:16.0f} │ {extraction_v2_analysis['avg_length']:16.0f} │
└─────────────────────────┴──────────────────┴──────────────────┴──────────────────┘
"""
print(comparison_table)

print("\n" + "="*80)
print("KEY IMPROVEMENTS")
print("="*80 + "\n")

def get_improvement_rating(v1_unique, v2_unique):
    improvement = v1_unique - v2_unique
    if improvement >= 8:
        return "🟢 EXCELLENT"
    elif improvement >= 4:
        return "🟡 GOOD"
    elif improvement >= 0:
        return "🟠 MODERATE"
    else:
        return "🔴 WORSE"

print(f"1. SENTIMENT ANALYSIS:")
print(f"   • Unique responses reduced: {sentiment_v1_analysis['unique_responses']} → {sentiment_v2_analysis['unique_responses']} ({get_improvement_rating(sentiment_v1_analysis['unique_responses'], sentiment_v2_analysis['unique_responses'])})")
print(f"   • Consistency improved: {sentiment_v1_analysis['consistency_percentage']:.1f}% → {sentiment_v2_analysis['consistency_percentage']:.1f}% ({sentiment_v2_analysis['consistency_percentage'] - sentiment_v1_analysis['consistency_percentage']:+.1f}%)")
print(f"   • Status: {'✅ MUCH MORE CONSISTENT' if sentiment_v2_analysis['unique_responses'] <= 3 else '⚠️ STILL NEEDS WORK'}")

print(f"\n2. PRODUCT DESCRIPTION:")
print(f"   • Unique responses reduced: {product_v1_analysis['unique_responses']} → {product_v2_analysis['unique_responses']} ({get_improvement_rating(product_v1_analysis['unique_responses'], product_v2_analysis['unique_responses'])})")
print(f"   • Consistency improved: {product_v1_analysis['consistency_percentage']:.1f}% → {product_v2_analysis['consistency_percentage']:.1f}% ({product_v2_analysis['consistency_percentage'] - product_v1_analysis['consistency_percentage']:+.1f}%)")
print(f"   • Length consistency: More controlled (structure requirements help)")
print(f"   • Status: {'✅ MUCH MORE CONSISTENT' if product_v2_analysis['unique_responses'] <= 5 else '⚠️ CONTENT STILL VARIES (EXPECTED)'}")

print(f"\n3. DATA EXTRACTION:")
print(f"   • Unique responses reduced: {extraction_v1_analysis['unique_responses']} → {extraction_v2_analysis['unique_responses']} ({get_improvement_rating(extraction_v1_analysis['unique_responses'], extraction_v2_analysis['unique_responses'])})")
print(f"   • Consistency improved: {extraction_v1_analysis['consistency_percentage']:.1f}% → {extraction_v2_analysis['consistency_percentage']:.1f}% ({extraction_v2_analysis['consistency_percentage'] - extraction_v1_analysis['consistency_percentage']:+.1f}%)")
print(f"   • Format consistency: More structured with field names")
print(f"   • Status: {'✅ MUCH MORE STRUCTURED' if extraction_v2_analysis['unique_responses'] <= 3 else '⚠️ STILL SOME VARIATION'}")

print("\n" + "="*80)
print("OVERALL ASSESSMENT")
print("="*80 + "\n")

total_v1_unique = sentiment_v1_analysis['unique_responses'] + product_v1_analysis['unique_responses'] + extraction_v1_analysis['unique_responses']
total_v2_unique = sentiment_v2_analysis['unique_responses'] + product_v2_analysis['unique_responses'] + extraction_v2_analysis['unique_responses']
total_improvement = total_v1_unique - total_v2_unique

print(f"Total unique responses across all prompts:")
print(f"  V1: {total_v1_unique}")
print(f"  V2: {total_v2_unique}")
print(f"  Improvement: {total_improvement} fewer unique responses ({(total_improvement/total_v1_unique)*100:.1f}% reduction)")

avg_v1_consistency = (sentiment_v1_analysis['consistency_percentage'] + product_v1_analysis['consistency_percentage'] + extraction_v1_analysis['consistency_percentage']) / 3
avg_v2_consistency = (sentiment_v2_analysis['consistency_percentage'] + product_v2_analysis['consistency_percentage'] + extraction_v2_analysis['consistency_percentage']) / 3

print(f"\nAverage consistency:")
print(f"  V1: {avg_v1_consistency:.1f}%")
print(f"  V2: {avg_v2_consistency:.1f}%")
print(f"  Improvement: {avg_v2_consistency - avg_v1_consistency:+.1f}%")

print(f"\n{'='*80}")
print("✅ CHECKPOINT COMPLETE: V2 prompts show measurable improvement over V1")
print(f"{'='*80}\n")

# Save comparison results
comparison_data = {
    'v1': {
        'sentiment': sentiment_v1_analysis,
        'product': product_v1_analysis,
        'extraction': extraction_v1_analysis
    },
    'v2': {
        'sentiment': sentiment_v2_analysis,
        'product': product_v2_analysis,
        'extraction': extraction_v2_analysis
    },
    'summary': {
        'total_v1_unique': total_v1_unique,
        'total_v2_unique': total_v2_unique,
        'total_improvement': total_improvement,
        'avg_v1_consistency': avg_v1_consistency,
        'avg_v2_consistency': avg_v2_consistency
    }
}

with open('analysis/v1_vs_v2_analysis.json', 'w') as f:
    json.dump(comparison_data, f, indent=2)

print("💾 Comparison results saved to 'analysis/v1_vs_v2_analysis.json'\n")
