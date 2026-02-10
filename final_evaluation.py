from helpers import call_openai, run_prompt_multiple_times, analyze_responses
import json
import time

# ================================================================================================
# STEP 13: FINAL EVALUATION AND COMPREHENSIVE COMPARISON
# ================================================================================================

print("\n" + "="*80)
print("FINAL EVALUATION: COMPREHENSIVE PROMPT ENGINEERING COMPARISON")
print("="*80 + "\n")

# ================================================================================================
# DEFINE ALL PROMPT VERSIONS
# ================================================================================================

# V1: Original (No constraints)
sentiment_v1 = 'Classify this customer message: "I love this product! It\'s exactly what I needed."'
product_v1 = "Create a product description for a wireless mouse that costs $29.99."
extraction_v1 = 'Extract information from this customer feedback: "I ordered item #12345 on March 15th. The delivery was fast but the packaging was damaged."'

# V2: Basic constraints and structure
sentiment_v2 = """
Analyze the sentiment of the following customer message and classify it into ONE category.

Customer message: "I love this product! It's exactly what I needed."

Instructions:
- Read the customer message carefully
- Determine the overall sentiment
- Respond with ONLY ONE WORD from these categories: positive, negative, neutral
- Do not include explanations, punctuation, or additional text
- Use lowercase only

Your response:"""

product_v2 = """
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

extraction_v2 = """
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

# V3: Advanced (Few-shot + CoT)
sentiment_v3 = """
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

extraction_v3 = """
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

product_v3 = """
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
# RUN COMPREHENSIVE 15-RUN TESTS
# ================================================================================================

print("Running comprehensive 15-run tests on all versions...")
print("This will take several minutes...\n")

# V1 Tests
print("="*80)
print("TESTING VERSION 1 (Original)")
print("="*80)
sentiment_v1_responses = run_prompt_multiple_times(sentiment_v1, "Sentiment V1", 15)
sentiment_v1_analysis = analyze_responses(sentiment_v1_responses, "Sentiment V1")

product_v1_responses = run_prompt_multiple_times(product_v1, "Product V1", 15)
product_v1_analysis = analyze_responses(product_v1_responses, "Product V1")

extraction_v1_responses = run_prompt_multiple_times(extraction_v1, "Extraction V1", 15)
extraction_v1_analysis = analyze_responses(extraction_v1_responses, "Extraction V1")

# V2 Tests
print("\n" + "="*80)
print("TESTING VERSION 2 (Constraints + Structure)")
print("="*80)
sentiment_v2_responses = run_prompt_multiple_times(sentiment_v2, "Sentiment V2", 15)
sentiment_v2_analysis = analyze_responses(sentiment_v2_responses, "Sentiment V2")

product_v2_responses = run_prompt_multiple_times(product_v2, "Product V2", 15)
product_v2_analysis = analyze_responses(product_v2_responses, "Product V2")

extraction_v2_responses = run_prompt_multiple_times(extraction_v2, "Extraction V2", 15)
extraction_v2_analysis = analyze_responses(extraction_v2_responses, "Extraction V2")

# V3 Tests
print("\n" + "="*80)
print("TESTING VERSION 3 (Few-Shot + CoT)")
print("="*80)
sentiment_v3_responses = run_prompt_multiple_times(sentiment_v3, "Sentiment V3", 15)
sentiment_v3_analysis = analyze_responses(sentiment_v3_responses, "Sentiment V3")

product_v3_responses = run_prompt_multiple_times(product_v3, "Product V3", 15)
product_v3_analysis = analyze_responses(product_v3_responses, "Product V3")

extraction_v3_responses = run_prompt_multiple_times(extraction_v3, "Extraction V3", 15)
extraction_v3_analysis = analyze_responses(extraction_v3_responses, "Extraction V3")

# ================================================================================================
# COMPREHENSIVE COMPARISON TABLE
# ================================================================================================

print("\n" + "="*80)
print("COMPREHENSIVE COMPARISON: V1 vs V2 vs V3")
print("="*80 + "\n")

print("📊 SENTIMENT ANALYSIS COMPARISON")
print("-" * 80)
sentiment_table = f"""
┌─────────────────────────┬──────────────────┬──────────────────┬──────────────────┐
│ Metric                  │       V1         │       V2         │       V3         │
├─────────────────────────┼──────────────────┼──────────────────┼──────────────────┤
│ Unique Responses        │ {sentiment_v1_analysis['unique_responses']:16} │ {sentiment_v2_analysis['unique_responses']:16} │ {sentiment_v3_analysis['unique_responses']:16} │
│ Consistency %           │ {sentiment_v1_analysis['consistency_percentage']:15.1f}% │ {sentiment_v2_analysis['consistency_percentage']:15.1f}% │ {sentiment_v3_analysis['consistency_percentage']:15.1f}% │
│ Avg Length (chars)      │ {sentiment_v1_analysis['avg_length']:16.0f} │ {sentiment_v2_analysis['avg_length']:16.0f} │ {sentiment_v3_analysis['avg_length']:16.0f} │
│ V1→V2 Improvement       │        -         │ {sentiment_v2_analysis['consistency_percentage'] - sentiment_v1_analysis['consistency_percentage']:+15.1f}% │        -         │
│ V1→V3 Improvement       │        -         │        -         │ {sentiment_v3_analysis['consistency_percentage'] - sentiment_v1_analysis['consistency_percentage']:+15.1f}% │
│ V2→V3 Improvement       │        -         │        -         │ {sentiment_v3_analysis['consistency_percentage'] - sentiment_v2_analysis['consistency_percentage']:+15.1f}% │
└─────────────────────────┴──────────────────┴──────────────────┴──────────────────┘
"""
print(sentiment_table)

print("\n📊 PRODUCT DESCRIPTION COMPARISON")
print("-" * 80)
product_table = f"""
┌─────────────────────────┬──────────────────┬──────────────────┬──────────────────┐
│ Metric                  │       V1         │       V2         │       V3         │
├─────────────────────────┼──────────────────┼──────────────────┼──────────────────┤
│ Unique Responses        │ {product_v1_analysis['unique_responses']:16} │ {product_v2_analysis['unique_responses']:16} │ {product_v3_analysis['unique_responses']:16} │
│ Consistency %           │ {product_v1_analysis['consistency_percentage']:15.1f}% │ {product_v2_analysis['consistency_percentage']:15.1f}% │ {product_v3_analysis['consistency_percentage']:15.1f}% │
│ Avg Length (chars)      │ {product_v1_analysis['avg_length']:16.0f} │ {product_v2_analysis['avg_length']:16.0f} │ {product_v3_analysis['avg_length']:16.0f} │
│ V1→V2 Improvement       │        -         │ {product_v2_analysis['consistency_percentage'] - product_v1_analysis['consistency_percentage']:+15.1f}% │        -         │
│ V1→V3 Improvement       │        -         │        -         │ {product_v3_analysis['consistency_percentage'] - product_v1_analysis['consistency_percentage']:+15.1f}% │
│ V2→V3 Improvement       │        -         │        -         │ {product_v3_analysis['consistency_percentage'] - product_v2_analysis['consistency_percentage']:+15.1f}% │
└─────────────────────────┴──────────────────┴──────────────────┴──────────────────┘
"""
print(product_table)

print("\n📊 DATA EXTRACTION COMPARISON")
print("-" * 80)
extraction_table = f"""
┌─────────────────────────┬──────────────────┬──────────────────┬──────────────────┐
│ Metric                  │       V1         │       V2         │       V3         │
├─────────────────────────┼──────────────────┼──────────────────┼──────────────────┤
│ Unique Responses        │ {extraction_v1_analysis['unique_responses']:16} │ {extraction_v2_analysis['unique_responses']:16} │ {extraction_v3_analysis['unique_responses']:16} │
│ Consistency %           │ {extraction_v1_analysis['consistency_percentage']:15.1f}% │ {extraction_v2_analysis['consistency_percentage']:15.1f}% │ {extraction_v3_analysis['consistency_percentage']:15.1f}% │
│ Avg Length (chars)      │ {extraction_v1_analysis['avg_length']:16.0f} │ {extraction_v2_analysis['avg_length']:16.0f} │ {extraction_v3_analysis['avg_length']:16.0f} │
│ V1→V2 Improvement       │        -         │ {extraction_v2_analysis['consistency_percentage'] - extraction_v1_analysis['consistency_percentage']:+15.1f}% │        -         │
│ V1→V3 Improvement       │        -         │        -         │ {extraction_v3_analysis['consistency_percentage'] - extraction_v1_analysis['consistency_percentage']:+15.1f}% │
│ V2→V3 Improvement       │        -         │        -         │ {extraction_v3_analysis['consistency_percentage'] - extraction_v2_analysis['consistency_percentage']:+15.1f}% │
└─────────────────────────┴──────────────────┴──────────────────┴──────────────────┘
"""
print(extraction_table)

# ================================================================================================
# IMPROVEMENT METRICS
# ================================================================================================

print("\n" + "="*80)
print("IMPROVEMENT METRICS SUMMARY")
print("="*80 + "\n")

# Calculate totals
total_v1 = sentiment_v1_analysis['unique_responses'] + product_v1_analysis['unique_responses'] + extraction_v1_analysis['unique_responses']
total_v2 = sentiment_v2_analysis['unique_responses'] + product_v2_analysis['unique_responses'] + extraction_v2_analysis['unique_responses']
total_v3 = sentiment_v3_analysis['unique_responses'] + product_v3_analysis['unique_responses'] + extraction_v3_analysis['unique_responses']

avg_v1 = (sentiment_v1_analysis['consistency_percentage'] + product_v1_analysis['consistency_percentage'] + extraction_v1_analysis['consistency_percentage']) / 3
avg_v2 = (sentiment_v2_analysis['consistency_percentage'] + product_v2_analysis['consistency_percentage'] + extraction_v2_analysis['consistency_percentage']) / 3
avg_v3 = (sentiment_v3_analysis['consistency_percentage'] + product_v3_analysis['consistency_percentage'] + extraction_v3_analysis['consistency_percentage']) / 3

print("📈 OVERALL METRICS:")
print(f"""
Total Unique Responses:
  V1: {total_v1}
  V2: {total_v2} ({total_v1 - total_v2} fewer, {((total_v1 - total_v2)/total_v1)*100:.1f}% reduction)
  V3: {total_v3} ({total_v1 - total_v3} fewer, {((total_v1 - total_v3)/total_v1)*100:.1f}% reduction)

Average Consistency:
  V1: {avg_v1:.1f}%
  V2: {avg_v2:.1f}% ({avg_v2 - avg_v1:+.1f}% improvement)
  V3: {avg_v3:.1f}% ({avg_v3 - avg_v1:+.1f}% improvement)
""")

print("🎯 TECHNIQUE EFFECTIVENESS:")
print(f"""
Sentiment Analysis:
  V1→V2 (Constraints):   {sentiment_v2_analysis['consistency_percentage'] - sentiment_v1_analysis['consistency_percentage']:+.1f}% improvement
  V2→V3 (Few-Shot):      {sentiment_v3_analysis['consistency_percentage'] - sentiment_v2_analysis['consistency_percentage']:+.1f}% improvement
  Total V1→V3:           {sentiment_v3_analysis['consistency_percentage'] - sentiment_v1_analysis['consistency_percentage']:+.1f}% improvement

Data Extraction:
  V1→V2 (Structure):     {extraction_v2_analysis['consistency_percentage'] - extraction_v1_analysis['consistency_percentage']:+.1f}% improvement
  V2→V3 (CoT):           {extraction_v3_analysis['consistency_percentage'] - extraction_v2_analysis['consistency_percentage']:+.1f}% improvement
  Total V1→V3:           {extraction_v3_analysis['consistency_percentage'] - extraction_v1_analysis['consistency_percentage']:+.1f}% improvement

Product Description:
  V1→V2 (Constraints):   {product_v2_analysis['consistency_percentage'] - product_v1_analysis['consistency_percentage']:+.1f}% improvement
  V2→V3 (Few-Shot):      {product_v3_analysis['consistency_percentage'] - product_v2_analysis['consistency_percentage']:+.1f}% improvement
  Total V1→V3:           {product_v3_analysis['consistency_percentage'] - product_v1_analysis['consistency_percentage']:+.1f}% improvement
""")

# ================================================================================================
# FINAL RECOMMENDATIONS
# ================================================================================================

print("="*80)
print("FINAL RECOMMENDATIONS")
print("="*80 + "\n")

print("✅ BEST PRACTICES IDENTIFIED:")
print("  1. Few-shot examples dramatically improve consistency (esp. sentiment)")
print("  2. Explicit constraints reduce output variability")
print("  3. Chain-of-Thought helps with complex reasoning tasks")
print("  4. Structured formats work well for data extraction")
print("  5. Examples are more effective than instructions alone")

print("\n📋 RECOMMENDED PROMPTS:")
print(f"  • Sentiment Analysis: V{'3' if sentiment_v3_analysis['consistency_percentage'] > sentiment_v2_analysis['consistency_percentage'] else '2'} ({max(sentiment_v2_analysis['consistency_percentage'], sentiment_v3_analysis['consistency_percentage']):.1f}% consistency)")
print(f"  • Data Extraction: V{'3' if extraction_v3_analysis['consistency_percentage'] > extraction_v2_analysis['consistency_percentage'] else '2'} ({max(extraction_v2_analysis['consistency_percentage'], extraction_v3_analysis['consistency_percentage']):.1f}% consistency)")
print(f"  • Product Description: V{'3' if product_v3_analysis['consistency_percentage'] > product_v2_analysis['consistency_percentage'] else '2'} ({max(product_v2_analysis['consistency_percentage'], product_v3_analysis['consistency_percentage']):.1f}% consistency)")

print("\n💡 KEY LEARNINGS:")
print("  • Start simple, add complexity only when needed")
print("  • Test variations to ensure robustness")
print("  • Few-shot examples > lengthy instructions")
print("  • Measure everything - consistency is key")
print("  • Iterate based on data, not assumptions")

# ================================================================================================
# SAVE FINAL EVALUATION
# ================================================================================================

final_evaluation = {
    'test_date': time.strftime('%Y-%m-%d %H:%M:%S'),
    'versions_tested': ['v1', 'v2', 'v3'],
    'v1': {
        'sentiment': sentiment_v1_analysis,
        'product': product_v1_analysis,
        'extraction': extraction_v1_analysis,
        'avg_consistency': avg_v1,
        'total_unique': total_v1
    },
    'v2': {
        'sentiment': sentiment_v2_analysis,
        'product': product_v2_analysis,
        'extraction': extraction_v2_analysis,
        'avg_consistency': avg_v2,
        'total_unique': total_v2
    },
    'v3': {
        'sentiment': sentiment_v3_analysis,
        'product': product_v3_analysis,
        'extraction': extraction_v3_analysis,
        'avg_consistency': avg_v3,
        'total_unique': total_v3
    },
    'improvements': {
        'v1_to_v2_avg_consistency': avg_v2 - avg_v1,
        'v1_to_v3_avg_consistency': avg_v3 - avg_v1,
        'v2_to_v3_avg_consistency': avg_v3 - avg_v2,
        'v1_to_v2_unique_reduction': total_v1 - total_v2,
        'v1_to_v3_unique_reduction': total_v1 - total_v3,
        'v2_to_v3_unique_reduction': total_v2 - total_v3
    },
    'recommendations': {
        'best_sentiment': 'v3' if sentiment_v3_analysis['consistency_percentage'] > sentiment_v2_analysis['consistency_percentage'] else 'v2',
        'best_extraction': 'v3' if extraction_v3_analysis['consistency_percentage'] > extraction_v2_analysis['consistency_percentage'] else 'v2',
        'best_product': 'v3' if product_v3_analysis['consistency_percentage'] > product_v2_analysis['consistency_percentage'] else 'v2'
    }
}

with open('analysis/final_evaluation.json', 'w') as f:
    json.dump(final_evaluation, f, indent=2)

print("\n" + "="*80)
print("✅ FINAL EVALUATION COMPLETE")
print("="*80)
print("\n💾 Comprehensive evaluation saved to 'analysis/final_evaluation.json'")
print("\nPrompt Engineering Lab Complete! 🎉")
print("="*80 + "\n")
