from helpers import call_openai, run_prompt_multiple_times, analyze_responses
import json

# ================================================================================================
# ADVANCED PROMPTS - VERSION 3 (Few-Shot + Chain-of-Thought)
# ================================================================================================

# ----------------------------------- STEP 9: SENTIMENT ANALYSIS (FEW-SHOT) --------------------------------
# Advanced sentiment analysis with few-shot examples
sentiment_prompt_v3 = """
Analyze the sentiment of customer messages and classify them into ONE category.

Examples:
Customer message: "The product broke after 2 days. Very disappointed."
Response: negative

Customer message: "It's okay, nothing special but does the job."
Response: neutral

Customer message: "Amazing quality! Exceeded my expectations."
Response: positive

Now classify this message:
Customer message: "I love this product! It's exactly what I needed."

Instructions:
- Respond with ONLY ONE WORD: positive, negative, or neutral
- Use lowercase only
- No explanations or additional text

Your response:"""

# ----------------------------------- STEP 10: DATA EXTRACTION (CHAIN-OF-THOUGHT) --------------------------------
# Advanced data extraction with Chain-of-Thought reasoning
extraction_prompt_v3 = """
Extract information from this customer feedback using step-by-step reasoning.

Customer feedback: "I ordered item #12345 on March 15th. The delivery was fast but the packaging was damaged."

Instructions:
1. First, identify what information is present in the feedback
2. Then, extract each piece of information
3. Finally, format the output using the exact field names below

Think through this step-by-step:
- What is the order/item number mentioned?
- What is the order date mentioned?
- What does the customer say about delivery speed?
- What does the customer say about packaging condition?

Output format (provide ONLY this, no reasoning in the final output):
ORDER_ID: [the order/item number]
ORDER_DATE: [the date mentioned]
DELIVERY_SPEED: [what customer said about delivery]
PACKAGING_CONDITION: [what customer said about packaging]

Your response:"""

# ----------------------------------- STEP 11: PRODUCT DESCRIPTION (FEW-SHOT + STRUCTURE) --------------------------------
# Advanced product description with few-shot examples and structure
product_prompt_v3 = """
Create a product description following the exact format shown in the examples below.

Example 1:
Product: Bluetooth Speaker ($39.99)
Description:
This bluetooth speaker delivers powerful sound in a compact design. Perfect for music lovers who want premium audio quality without the bulk, it enhances any listening experience at home or on the go.

Featuring advanced bluetooth 5.0 connectivity, this speaker pairs instantly with your devices and maintains a stable connection up to 30 feet away. The rechargeable battery provides up to 12 hours of continuous playback, while the durable water-resistant exterior ensures reliable performance in any environment. Premium drivers deliver rich bass and crystal-clear highs for exceptional sound quality.

Transform your audio experience today with this versatile bluetooth speaker.

Example 2:
Product: USB-C Cable ($12.99)
Description:
This USB-C cable provides fast charging and reliable data transfer for all your devices. Designed for users who demand quality and durability, it ensures your devices stay powered and connected throughout the day.

Built with reinforced connectors and a braided nylon exterior, this cable withstands daily wear and tear while maintaining peak performance. It supports fast charging up to 60W for rapid power delivery, enables high-speed data transfer at 480 Mbps, and measures 6 feet in length for comfortable use. The universal USB-C compatibility works seamlessly with smartphones, tablets, and laptops.

Upgrade your charging setup with this dependable USB-C cable.

Now create a description for this product:
Product: Wireless Mouse ($29.99)

Requirements:
- Follow the EXACT 3-paragraph structure shown in examples
- Paragraph 1: Overview and main benefit (2-3 sentences)
- Paragraph 2: Key features - must mention wireless connectivity, ergonomic design, and battery life (3-4 sentences)
- Paragraph 3: Call-to-action (1-2 sentences)
- Start with "This wireless mouse"
- Length: 150-200 words
- Professional tone, avoid excessive exclamation marks

Your response:"""

# ================================================================================================
# TESTING ADVANCED PROMPTS (V3)
# ================================================================================================

print("\n" + "="*80)
print("STEP 9: TESTING FEW-SHOT SENTIMENT PROMPT (v3)")
print("="*80)
result_v3 = call_openai(sentiment_prompt_v3)
print(f"\nResult: '{result_v3}'")
print(f"Length: {len(result_v3)} characters")
print(f"Is single word: {len(result_v3.split()) == 1}")
print("="*80 + "\n")

print("\n" + "="*80)
print("STEP 10: TESTING CHAIN-OF-THOUGHT DATA EXTRACTION PROMPT (v3)")
print("="*80)
result_v3 = call_openai(extraction_prompt_v3)
print(f"\nResult:\n{result_v3}")
print(f"\nLength: {len(result_v3)} characters")
has_order_id = "ORDER_ID:" in result_v3
has_order_date = "ORDER_DATE:" in result_v3
has_delivery_speed = "DELIVERY_SPEED:" in result_v3
has_packaging = "PACKAGING_CONDITION:" in result_v3
print(f"Contains required fields: ORDER_ID={has_order_id}, ORDER_DATE={has_order_date}, DELIVERY_SPEED={has_delivery_speed}, PACKAGING_CONDITION={has_packaging}")
print(f"All fields present: {all([has_order_id, has_order_date, has_delivery_speed, has_packaging])}")
print("="*80 + "\n")

print("\n" + "="*80)
print("STEP 11: TESTING FEW-SHOT + STRUCTURE PRODUCT DESCRIPTION PROMPT (v3)")
print("="*80)
result_v3 = call_openai(product_prompt_v3)
print(f"\nResult:\n{result_v3}")
print(f"\nLength: {len(result_v3)} characters")
word_count = len(result_v3.split())
print(f"Word count: {word_count} words")
paragraph_count = len([p for p in result_v3.split('\n\n') if p.strip()])
print(f"Paragraphs: {paragraph_count}")
print(f"Meets length requirement (150-200 words): {150 <= word_count <= 200}")
print(f"Starts with 'This wireless mouse': {result_v3.strip().startswith('This wireless mouse')}")
print("="*80 + "\n")

# ================================================================================================
# COMPREHENSIVE ANALYSIS (15 RUNS)
# ================================================================================================

print("\n" + "="*80)
print("COMPREHENSIVE 15-RUN ANALYSIS FOR V3 PROMPTS")
print("="*80)

# Test V3 Prompts (15 runs)
print("\nTesting V3 prompts (few-shot + CoT)...")
sentiment_v3_responses = run_prompt_multiple_times(sentiment_prompt_v3, "Sentiment V3", 15)
sentiment_v3_analysis = analyze_responses(sentiment_v3_responses, "Sentiment V3")

extraction_v3_responses = run_prompt_multiple_times(extraction_prompt_v3, "Extraction V3", 15)
extraction_v3_analysis = analyze_responses(extraction_v3_responses, "Extraction V3")

product_v3_responses = run_prompt_multiple_times(product_prompt_v3, "Product V3", 15)
product_v3_analysis = analyze_responses(product_v3_responses, "Product V3")

# ================================================================================================
# CHECKPOINT: COMPARE V1 vs V3 CONSISTENCY
# ================================================================================================

print("\n" + "="*80)
print("CHECKPOINT: COMPARING V1 vs V3 CONSISTENCY (15 RUNS EACH)")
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

# ================================================================================================
# COMPARISON RESULTS
# ================================================================================================

print("\n" + "="*80)
print("V1 vs V3 COMPARISON TABLE")
print("="*80 + "\n")

comparison_table = f"""
┌─────────────────────────┬──────────────────┬──────────────────┬──────────────────┐
│                         │   SENTIMENT      │   PRODUCT DESC   │  DATA EXTRACTION │
├─────────────────────────┼──────────────────┼──────────────────┼──────────────────┤
│ V1 Unique Responses     │ {sentiment_v1_analysis['unique_responses']:16} │ {product_v1_analysis['unique_responses']:16} │ {extraction_v1_analysis['unique_responses']:16} │
│ V3 Unique Responses     │ {sentiment_v3_analysis['unique_responses']:16} │ {product_v3_analysis['unique_responses']:16} │ {extraction_v3_analysis['unique_responses']:16} │
│ Improvement             │ {sentiment_v1_analysis['unique_responses'] - sentiment_v3_analysis['unique_responses']:16} │ {product_v1_analysis['unique_responses'] - product_v3_analysis['unique_responses']:16} │ {extraction_v1_analysis['unique_responses'] - extraction_v3_analysis['unique_responses']:16} │
├─────────────────────────┼──────────────────┼──────────────────┼──────────────────┤
│ V1 Consistency %        │ {sentiment_v1_analysis['consistency_percentage']:15.1f}% │ {product_v1_analysis['consistency_percentage']:15.1f}% │ {extraction_v1_analysis['consistency_percentage']:15.1f}% │
│ V3 Consistency %        │ {sentiment_v3_analysis['consistency_percentage']:15.1f}% │ {product_v3_analysis['consistency_percentage']:15.1f}% │ {extraction_v3_analysis['consistency_percentage']:15.1f}% │
│ Improvement             │ {sentiment_v3_analysis['consistency_percentage'] - sentiment_v1_analysis['consistency_percentage']:+15.1f}% │ {product_v3_analysis['consistency_percentage'] - product_v1_analysis['consistency_percentage']:+15.1f}% │ {extraction_v3_analysis['consistency_percentage'] - extraction_v1_analysis['consistency_percentage']:+15.1f}% │
├─────────────────────────┼──────────────────┼──────────────────┼──────────────────┤
│ V1 Avg Length           │ {sentiment_v1_analysis['avg_length']:16.0f} │ {product_v1_analysis['avg_length']:16.0f} │ {extraction_v1_analysis['avg_length']:16.0f} │
│ V3 Avg Length           │ {sentiment_v3_analysis['avg_length']:16.0f} │ {product_v3_analysis['avg_length']:16.0f} │ {extraction_v3_analysis['avg_length']:16.0f} │
└─────────────────────────┴──────────────────┴──────────────────┴──────────────────┘
"""
print(comparison_table)

print("\n" + "="*80)
print("KEY IMPROVEMENTS")
print("="*80 + "\n")

def get_improvement_rating(v1_unique, v3_unique):
    improvement = v1_unique - v3_unique
    if improvement >= 10:
        return "🟢 EXCELLENT"
    elif improvement >= 6:
        return "🟡 GOOD"
    elif improvement >= 0:
        return "🟠 MODERATE"
    else:
        return "🔴 WORSE"

print(f"1. SENTIMENT ANALYSIS (Few-Shot):")
print(f"   • Technique: Few-shot examples (3 examples)")
print(f"   • Unique responses reduced: {sentiment_v1_analysis['unique_responses']} → {sentiment_v3_analysis['unique_responses']} ({get_improvement_rating(sentiment_v1_analysis['unique_responses'], sentiment_v3_analysis['unique_responses'])})")
print(f"   • Consistency improved: {sentiment_v1_analysis['consistency_percentage']:.1f}% → {sentiment_v3_analysis['consistency_percentage']:.1f}% ({sentiment_v3_analysis['consistency_percentage'] - sentiment_v1_analysis['consistency_percentage']:+.1f}%)")
print(f"   • Target achieved: {'✅ YES (80%+ consistency)' if sentiment_v3_analysis['consistency_percentage'] >= 80 else '⚠️ NOT YET'}")

print(f"\n2. DATA EXTRACTION (Chain-of-Thought):")
print(f"   • Technique: Chain-of-Thought reasoning")
print(f"   • Unique responses reduced: {extraction_v1_analysis['unique_responses']} → {extraction_v3_analysis['unique_responses']} ({get_improvement_rating(extraction_v1_analysis['unique_responses'], extraction_v3_analysis['unique_responses'])})")
print(f"   • Consistency improved: {extraction_v1_analysis['consistency_percentage']:.1f}% → {extraction_v3_analysis['consistency_percentage']:.1f}% ({extraction_v3_analysis['consistency_percentage'] - extraction_v1_analysis['consistency_percentage']:+.1f}%)")
print(f"   • Reasoning quality: {'✅ IMPROVED' if extraction_v3_analysis['unique_responses'] <= 3 else '⚠️ MODERATE'}")

print(f"\n3. PRODUCT DESCRIPTION (Few-Shot + Structure):")
print(f"   • Technique: Few-shot examples + structured format")
print(f"   • Unique responses reduced: {product_v1_analysis['unique_responses']} → {product_v3_analysis['unique_responses']} ({get_improvement_rating(product_v1_analysis['unique_responses'], product_v3_analysis['unique_responses'])})")
print(f"   • Consistency improved: {product_v1_analysis['consistency_percentage']:.1f}% → {product_v3_analysis['consistency_percentage']:.1f}% ({product_v3_analysis['consistency_percentage'] - product_v1_analysis['consistency_percentage']:+.1f}%)")
print(f"   • Format consistency: {'✅ HIGH' if product_v3_analysis['unique_responses'] <= 8 else '⚠️ MODERATE'}")

print("\n" + "="*80)
print("OVERALL ASSESSMENT")
print("="*80 + "\n")

total_v1_unique = sentiment_v1_analysis['unique_responses'] + product_v1_analysis['unique_responses'] + extraction_v1_analysis['unique_responses']
total_v3_unique = sentiment_v3_analysis['unique_responses'] + product_v3_analysis['unique_responses'] + extraction_v3_analysis['unique_responses']
total_improvement = total_v1_unique - total_v3_unique

print(f"Total unique responses across all prompts:")
print(f"  V1: {total_v1_unique}")
print(f"  V3: {total_v3_unique}")
print(f"  Improvement: {total_improvement} fewer unique responses ({(total_improvement/total_v1_unique)*100:.1f}% reduction)")

avg_v1_consistency = (sentiment_v1_analysis['consistency_percentage'] + product_v1_analysis['consistency_percentage'] + extraction_v1_analysis['consistency_percentage']) / 3
avg_v3_consistency = (sentiment_v3_analysis['consistency_percentage'] + product_v3_analysis['consistency_percentage'] + extraction_v3_analysis['consistency_percentage']) / 3

print(f"\nAverage consistency:")
print(f"  V1: {avg_v1_consistency:.1f}%")
print(f"  V3: {avg_v3_consistency:.1f}%")
print(f"  Improvement: {avg_v3_consistency - avg_v1_consistency:+.1f}%")

print(f"\n🎯 ADVANCED TECHNIQUES IMPACT:")
print(f"  • Few-Shot Examples: {'✅ HIGHLY EFFECTIVE' if sentiment_v3_analysis['consistency_percentage'] >= 80 else '⚠️ NEEDS REFINEMENT'}")
print(f"  • Chain-of-Thought: {'✅ IMPROVED REASONING' if extraction_v3_analysis['unique_responses'] <= 3 else '⚠️ MODERATE EFFECT'}")
print(f"  • Combined Approach: {'✅ STRONG RESULTS' if product_v3_analysis['unique_responses'] <= product_v1_analysis['unique_responses'] / 2 else '⚠️ PARTIAL SUCCESS'}")

print(f"\n{'='*80}")
print("✅ CHECKPOINT COMPLETE: V3 prompts demonstrate advanced prompt engineering")
print(f"{'='*80}\n")

# Save comparison results
comparison_data = {
    'v1': {
        'sentiment': sentiment_v1_analysis,
        'product': product_v1_analysis,
        'extraction': extraction_v1_analysis
    },
    'v3': {
        'sentiment': sentiment_v3_analysis,
        'product': product_v3_analysis,
        'extraction': extraction_v3_analysis
    },
    'summary': {
        'total_v1_unique': total_v1_unique,
        'total_v3_unique': total_v3_unique,
        'total_improvement': total_improvement,
        'avg_v1_consistency': avg_v1_consistency,
        'avg_v3_consistency': avg_v3_consistency,
        'techniques_used': {
            'sentiment': 'Few-Shot Examples (3 examples)',
            'extraction': 'Chain-of-Thought Reasoning',
            'product': 'Few-Shot Examples + Structured Format'
        }
    }
}

with open('analysis/v1_vs_v3_analysis.json', 'w') as f:
    json.dump(comparison_data, f, indent=2)

print("💾 Comparison results saved to 'analysis/v1_vs_v3_analysis.json'\n")
