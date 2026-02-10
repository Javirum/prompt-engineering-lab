from helpers import call_openai, run_prompt_multiple_times, analyze_responses
import json

# ================================================================================================
# PART 5: TUNING FOR DIFFERENT TASKS - TASK VARIATIONS
# ================================================================================================

# Import best prompts from V3
from prompts_v3 import sentiment_prompt_v3, extraction_prompt_v3, product_prompt_v3

print("\n" + "="*80)
print("STEP 12: TESTING PROMPTS ON TASK VARIATIONS")
print("="*80 + "\n")

# ================================================================================================
# SENTIMENT ANALYSIS VARIATIONS
# ================================================================================================

sentiment_variations = {
    "negative_extreme": "This product is absolutely terrible. Worst purchase ever. Complete waste of money!",
    "negative_mild": "Not quite what I expected. Feels a bit cheap for the price.",
    "neutral_factual": "The product arrived on time. It has the features listed in the description.",
    "neutral_mixed": "Good battery life, but the design could be better. Average overall.",
    "positive_mild": "Pretty good product. Does what it's supposed to do.",
    "positive_extreme": "AMAZING! This is the best product I've ever bought! Love it!",
    "sarcastic": "Oh great, another broken product. Just what I needed. Thanks a lot.",
    "question": "Is this product actually worth the price? I'm not sure yet."
}

print("=" * 80)
print("SENTIMENT ANALYSIS VARIATIONS")
print("=" * 80 + "\n")

sentiment_variation_results = {}
for variation_name, message in sentiment_variations.items():
    # Create variation-specific prompt
    test_prompt = sentiment_prompt_v3.replace(
        '"I love this product! It\'s exactly what I needed."',
        f'"{message}"'
    )

    print(f"\nTesting: {variation_name}")
    print(f"Message: \"{message}\"")

    result = call_openai(test_prompt)
    sentiment_variation_results[variation_name] = {
        'message': message,
        'response': result,
        'is_single_word': len(result.split()) == 1,
        'length': len(result)
    }
    print(f"Result: '{result}' ({'✓' if len(result.split()) == 1 else '✗ Multiple words'})")

# ================================================================================================
# DATA EXTRACTION VARIATIONS
# ================================================================================================

extraction_variations = {
    "simple": "Order #789 placed on Jan 5th.",
    "complex": "I purchased items #12345, #12346, and #12347 on March 15th, 2024. The first two arrived quickly on March 18th with perfect packaging, but item #12347 came on March 25th with damaged packaging.",
    "missing_info": "I ordered something last month. It arrived damaged.",
    "informal": "Got my stuff (order 555) yesterday. Package was beat up but item's fine lol.",
    "formal": "Reference Order Number: 2024-ABC-12345. Order Date: 15 March 2024. Delivery Status: Expedited. Packaging Assessment: Compromised integrity upon arrival.",
    "dates_various": "Ordered item #999 on 3/15/24. Delivered super fast (like 2 days). Box was crushed.",
    "no_order_id": "Placed my order on March 1st. Delivery was slow and the box arrived damaged.",
    "ambiguous": "The package came quickly but wasn't in great shape. Order from last week."
}

print("\n" + "=" * 80)
print("DATA EXTRACTION VARIATIONS")
print("=" * 80 + "\n")

extraction_variation_results = {}
for variation_name, feedback in extraction_variations.items():
    # Create variation-specific prompt
    test_prompt = extraction_prompt_v3.replace(
        '"I ordered item #12345 on March 15th. The delivery was fast but the packaging was damaged."',
        f'"{feedback}"'
    )

    print(f"\nTesting: {variation_name}")
    print(f"Feedback: \"{feedback}\"")

    result = call_openai(test_prompt)

    # Check for required fields
    has_order_id = "ORDER_ID:" in result
    has_order_date = "ORDER_DATE:" in result
    has_delivery = "DELIVERY_SPEED:" in result
    has_packaging = "PACKAGING_CONDITION:" in result

    extraction_variation_results[variation_name] = {
        'feedback': feedback,
        'response': result,
        'has_all_fields': all([has_order_id, has_order_date, has_delivery, has_packaging]),
        'field_count': sum([has_order_id, has_order_date, has_delivery, has_packaging])
    }

    print(f"Result: {result[:100]}...")
    print(f"Fields present: {sum([has_order_id, has_order_date, has_delivery, has_packaging])}/4 ({'✓' if all([has_order_id, has_order_date, has_delivery, has_packaging]) else '✗'})")

# ================================================================================================
# PRODUCT DESCRIPTION VARIATIONS
# ================================================================================================

product_variations = {
    "different_product": "Gaming keyboard ($79.99)",
    "cheaper_product": "Phone case ($9.99)",
    "expensive_product": "Laptop stand ($149.99)",
    "tech_product": "USB hub ($24.99)",
    "non_tech": "Water bottle ($15.99)",
    "similar_product": "Wireless keyboard ($34.99)",
    "no_price": "Bluetooth headphones",
    "with_specs": "Mechanical keyboard ($89.99, RGB backlit, Cherry MX switches)"
}

print("\n" + "=" * 80)
print("PRODUCT DESCRIPTION VARIATIONS")
print("=" * 80 + "\n")

product_variation_results = {}
for variation_name, product_info in product_variations.items():
    # Create variation-specific prompt
    test_prompt = product_prompt_v3.replace(
        'Wireless Mouse ($29.99)',
        product_info
    ).replace(
        'wireless mouse',
        product_info.split('(')[0].strip().lower()
    )

    print(f"\nTesting: {variation_name}")
    print(f"Product: {product_info}")

    result = call_openai(test_prompt, temperature=0.2)
    word_count = len(result.split())
    paragraph_count = len([p for p in result.split('\n\n') if p.strip()])

    product_variation_results[variation_name] = {
        'product': product_info,
        'response': result,
        'word_count': word_count,
        'paragraph_count': paragraph_count,
        'meets_word_req': 150 <= word_count <= 200,
        'meets_para_req': paragraph_count == 3
    }

    print(f"Word count: {word_count} ({'✓' if 150 <= word_count <= 200 else '✗'})")
    print(f"Paragraphs: {paragraph_count} ({'✓' if paragraph_count == 3 else '✗'})")

# ================================================================================================
# ANALYSIS OF VARIATION PERFORMANCE
# ================================================================================================

print("\n" + "="*80)
print("VARIATION PERFORMANCE ANALYSIS")
print("="*80 + "\n")

# Sentiment Analysis
print("📊 SENTIMENT ANALYSIS PERFORMANCE:")
single_word_count = sum(1 for r in sentiment_variation_results.values() if r['is_single_word'])
total_sentiment = len(sentiment_variation_results)
print(f"  • Single-word responses: {single_word_count}/{total_sentiment} ({(single_word_count/total_sentiment)*100:.1f}%)")
print(f"  • Challenges identified:")
for name, result in sentiment_variation_results.items():
    if not result['is_single_word']:
        print(f"    - {name}: '{result['response']}' (multiple words)")

# Data Extraction
print("\n📊 DATA EXTRACTION PERFORMANCE:")
all_fields_count = sum(1 for r in extraction_variation_results.values() if r['has_all_fields'])
total_extraction = len(extraction_variation_results)
print(f"  • All fields extracted: {all_fields_count}/{total_extraction} ({(all_fields_count/total_extraction)*100:.1f}%)")
print(f"  • Challenges identified:")
for name, result in extraction_variation_results.items():
    if not result['has_all_fields']:
        print(f"    - {name}: {result['field_count']}/4 fields ({result['feedback'][:50]}...)")

# Product Description
print("\n📊 PRODUCT DESCRIPTION PERFORMANCE:")
word_req_count = sum(1 for r in product_variation_results.values() if r['meets_word_req'])
para_req_count = sum(1 for r in product_variation_results.values() if r['meets_para_req'])
total_product = len(product_variation_results)
print(f"  • Meets word count (150-200): {word_req_count}/{total_product} ({(word_req_count/total_product)*100:.1f}%)")
print(f"  • Meets paragraph count (3): {para_req_count}/{total_product} ({(para_req_count/total_product)*100:.1f}%)")
print(f"  • Challenges identified:")
for name, result in product_variation_results.items():
    if not (result['meets_word_req'] and result['meets_para_req']):
        print(f"    - {name}: {result['word_count']} words, {result['paragraph_count']} paragraphs")

# ================================================================================================
# INSIGHTS AND RECOMMENDATIONS
# ================================================================================================

print("\n" + "="*80)
print("INSIGHTS AND RECOMMENDATIONS")
print("="*80 + "\n")

print("✅ WHAT WORKS WELL:")
if single_word_count/total_sentiment >= 0.75:
    print("  • Sentiment Analysis: Few-shot examples handle most variations effectively")
else:
    print("  • Sentiment Analysis: Needs improvement for edge cases")

if all_fields_count/total_extraction >= 0.75:
    print("  • Data Extraction: CoT reasoning adapts well to different formats")
else:
    print("  • Data Extraction: Struggles with missing information scenarios")

if para_req_count/total_product >= 0.75:
    print("  • Product Description: Structure constraints work across product types")
else:
    print("  • Product Description: Structure varies with different products")

print("\n⚠️ NEEDS ADJUSTMENT:")
print("  • Sarcasm and ambiguous sentiment require additional examples")
print("  • Missing data scenarios need explicit handling instructions")
print("  • Product descriptions need clearer paragraph separation requirements")

print("\n🔧 TUNING RECOMMENDATIONS:")
print("  1. Add edge case examples (sarcasm, questions) to sentiment prompt")
print("  2. Add instructions for handling missing data in extraction prompt")
print("  3. Strengthen paragraph structure requirements in product prompt")
print("  4. Consider adding validation rules for each task type")

# Save variation test results
variation_results = {
    'sentiment_variations': sentiment_variation_results,
    'extraction_variations': extraction_variation_results,
    'product_variations': product_variation_results,
    'performance_summary': {
        'sentiment_single_word_rate': (single_word_count/total_sentiment)*100,
        'extraction_all_fields_rate': (all_fields_count/total_extraction)*100,
        'product_word_req_rate': (word_req_count/total_product)*100,
        'product_para_req_rate': (para_req_count/total_product)*100
    }
}

with open('analysis/variation_test_results.json', 'w') as f:
    json.dump(variation_results, f, indent=2)

print("\n💾 Variation test results saved to 'analysis/variation_test_results.json'")
print("\n" + "="*80)
print("✅ STEP 12 COMPLETE: Task variations tested and analyzed")
print("="*80 + "\n")
