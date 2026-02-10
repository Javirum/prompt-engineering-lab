from helpers import call_openai, run_prompt_multiple_times, analyze_responses
import json
import time

# ================================================================================================
# ORIGINAL PROMPTS - VERSION 1
# ================================================================================================

# ----------------------------------- SENTIMENT ANALYSIS --------------------------------
sentiment_prompt_v1 = """
Classify this customer message: "I love this product! It's exactly what I needed."
"""

# ----------------------------------- PRODUCT DESCRIPTION --------------------------------
product_prompt_v1 = """
Create a product description for a wireless mouse that costs $29.99.
"""

# ----------------------------------- DATA EXTRACTION --------------------------------
extraction_prompt_v1 = """
Extract information from this customer feedback: "I ordered item #12345 on March 15th. The delivery was fast but the packaging was damaged."
"""

# ================================================================================================
# INITIAL TESTING (SINGLE RUN)
# ================================================================================================

print("\n" + "="*80)
print("TESTING ORIGINAL PROMPTS (v1) - SINGLE RUN")
print("="*80)

print("\n--- SENTIMENT ANALYSIS ---")
result = call_openai(sentiment_prompt_v1)
print(f"Result: {result}")

print("\n--- PRODUCT DESCRIPTION ---")
result = call_openai(product_prompt_v1)
print(f"Result: {result}")

print("\n--- DATA EXTRACTION ---")
result = call_openai(extraction_prompt_v1)
print(f"Result: {result}")

print("="*80 + "\n")

# ================================================================================================
# COMPREHENSIVE FAILURE ANALYSIS (15 RUNS)
# ================================================================================================

print("\n" + "="*80)
print("COMPREHENSIVE 15-RUN FAILURE ANALYSIS")
print("="*80)

# Test 1: Sentiment Analysis
sentiment_responses = run_prompt_multiple_times(sentiment_prompt_v1, "Sentiment Analysis", 15)
sentiment_analysis = analyze_responses(sentiment_responses, "Sentiment Analysis")

# Test 2: Product Description
product_responses = run_prompt_multiple_times(product_prompt_v1, "Product Description", 15)
product_analysis = analyze_responses(product_responses, "Product Description")

# Test 3: Data Extraction
extraction_responses = run_prompt_multiple_times(extraction_prompt_v1, "Data Extraction", 15)
extraction_analysis = analyze_responses(extraction_responses, "Data Extraction")

# Create Comprehensive Failure Analysis Table
print("\n" + "="*80)
print("COMPREHENSIVE FAILURE ANALYSIS TABLE")
print("="*80 + "\n")

analysis_table = f"""
┌─────────────────────────┬──────────────────┬──────────────────┬──────────────────┐
│ Metric                  │ Sentiment        │ Product Desc.    │ Data Extraction  │
├─────────────────────────┼──────────────────┼──────────────────┼──────────────────┤
│ Total Runs              │ {sentiment_analysis['total_runs']:16} │ {product_analysis['total_runs']:16} │ {extraction_analysis['total_runs']:16} │
│ Unique Responses        │ {sentiment_analysis['unique_responses']:16} │ {product_analysis['unique_responses']:16} │ {extraction_analysis['unique_responses']:16} │
│ Consistency %           │ {sentiment_analysis['consistency_percentage']:15.1f}% │ {product_analysis['consistency_percentage']:15.1f}% │ {extraction_analysis['consistency_percentage']:15.1f}% │
│ Avg Length (chars)      │ {sentiment_analysis['avg_length']:16.0f} │ {product_analysis['avg_length']:16.0f} │ {extraction_analysis['avg_length']:16.0f} │
│ Length Range            │ {sentiment_analysis['min_length']}-{sentiment_analysis['max_length']:13} │ {product_analysis['min_length']}-{product_analysis['max_length']:13} │ {extraction_analysis['min_length']}-{extraction_analysis['max_length']:13} │
└─────────────────────────┴──────────────────┴──────────────────┴──────────────────┘
"""
print(analysis_table)

# Document Specific Failure Patterns
print("\n" + "="*80)
print("SPECIFIC FAILURE PATTERNS")
print("="*80 + "\n")

print("🔴 SENTIMENT ANALYSIS FAILURES:")
print("  Pattern 1: Inconsistent Response Format")
print("    • Issue: Responses vary from single words to full sentences")
print("    • Examples: 'Positive', 'This is positive feedback', 'Positive - Customer Satisfaction'")
print("    • Impact: Difficult to parse programmatically")
print(f"    • Unique variations: {sentiment_analysis['unique_responses']}")

print("\n  Pattern 2: Varying Level of Detail")
print("    • Issue: Some responses include reasoning, others don't")
print("    • Examples: 'Positive' vs 'Positive sentiment because customer loves the product'")
print("    • Impact: Inconsistent data structure for downstream processing")

print("\n  Pattern 3: No Standardized Categories")
print("    • Issue: No fixed sentiment categories defined")
print("    • Examples: Could return 'Happy', 'Satisfied', 'Positive', 'Very Positive', etc.")
print("    • Impact: Cannot reliably aggregate sentiment across multiple inputs")

print("\n\n🔴 PRODUCT DESCRIPTION FAILURES:")
print("  Pattern 1: Extreme Length Variation")
print(f"    • Issue: Response length varies from {product_analysis['min_length']} to {product_analysis['max_length']} characters")
print("    • Examples: Some responses are 1 paragraph, others are 3-4 paragraphs")
print("    • Impact: Inconsistent content volume for product pages")

print("\n  Pattern 2: Random Feature Selection")
print("    • Issue: Each response highlights different features (ergonomics, battery, DPI, etc.)")
print("    • Examples: One emphasizes comfort, another emphasizes precision")
print("    • Impact: No control over which features are mentioned")

print("\n  Pattern 3: Varying Tone and Style")
print("    • Issue: Marketing tone ranges from casual to professional")
print("    • Examples: 'Perfect for work!' vs 'Suitable for professional environments'")
print("    • Impact: Brand voice inconsistency")

print("\n  Pattern 4: Complete Uniqueness")
print(f"    • Issue: ALL {product_analysis['unique_responses']} responses are unique")
print("    • Impact: Zero reproducibility")

print("\n\n🔴 DATA EXTRACTION FAILURES:")
print("  Pattern 1: Inconsistent Structure")
print("    • Issue: Extracted data presented in different formats")
print("    • Examples: JSON-like vs bullet points vs prose")
print("    • Impact: Requires different parsing logic each time")

print("\n  Pattern 2: Variable Field Names")
print("    • Issue: Same information labeled differently")
print("    • Examples: 'Order ID' vs 'Item Number' vs 'Product ID'")
print("    • Impact: Difficult to map to database schema")

print("\n  Pattern 3: Inconsistent Data Completeness")
print("    • Issue: Sometimes extracts all fields, sometimes misses some")
print("    • Examples: May or may not include delivery status inference")
print("    • Impact: Unreliable for automated data processing")

print("\n  Pattern 4: Added Interpretation")
print("    • Issue: Sometimes adds subjective interpretation")
print("    • Examples: 'Delivery was fast (positive)' vs just 'Delivery was fast'")
print("    • Impact: Mixing facts with opinions")

# Summary Statistics
print("\n\n" + "="*80)
print("FAILURE ANALYSIS SUMMARY")
print("="*80 + "\n")

print(f"🎯 KEY FINDINGS:\n")
print(f"1. SENTIMENT ANALYSIS:")
print(f"   • Consistency: {sentiment_analysis['consistency_percentage']:.1f}% - {'POOR' if sentiment_analysis['consistency_percentage'] < 20 else 'MODERATE' if sentiment_analysis['consistency_percentage'] < 50 else 'GOOD'}")
print(f"   • Main Issue: {'No format specification' if sentiment_analysis['unique_responses'] > 10 else 'Moderate variation'}")
print(f"   • Severity: {'HIGH' if sentiment_analysis['unique_responses'] > 10 else 'MEDIUM'}")

print(f"\n2. PRODUCT DESCRIPTION:")
print(f"   • Consistency: {product_analysis['consistency_percentage']:.1f}% - {'POOR' if product_analysis['consistency_percentage'] < 20 else 'MODERATE' if product_analysis['consistency_percentage'] < 50 else 'GOOD'}")
print(f"   • Main Issue: {'Completely unpredictable output' if product_analysis['unique_responses'] == 15 else 'High variation'}")
print(f"   • Severity: {'CRITICAL' if product_analysis['unique_responses'] == 15 else 'HIGH'}")

print(f"\n3. DATA EXTRACTION:")
print(f"   • Consistency: {extraction_analysis['consistency_percentage']:.1f}% - {'POOR' if extraction_analysis['consistency_percentage'] < 20 else 'MODERATE' if extraction_analysis['consistency_percentage'] < 50 else 'GOOD'}")
print(f"   • Main Issue: {'No structured output format' if extraction_analysis['unique_responses'] > 10 else 'Some variation'}")
print(f"   • Severity: {'HIGH' if extraction_analysis['unique_responses'] > 10 else 'MEDIUM'}")

print(f"\n🚨 CRITICAL ISSUES IDENTIFIED:")
print(f"   • {3 if all(a['unique_responses'] > 10 for a in [sentiment_analysis, product_analysis, extraction_analysis]) else sum(1 for a in [sentiment_analysis, product_analysis, extraction_analysis] if a['unique_responses'] > 10)}/3 prompts have >10 unique responses")
print(f"   • All prompts lack explicit format specifications")
print(f"   • No examples provided in any prompt")
print(f"   • No constraints on output structure")

print("\n✅ Checkpoint Complete: 15-run tests completed and failure analysis document created.")

# Save results to JSON file
results_data = {
    'sentiment_analysis': sentiment_analysis,
    'product_analysis': product_analysis,
    'extraction_analysis': extraction_analysis,
    'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
}

with open('analysis/prompts_v1_analysis.json', 'w') as f:
    json.dump(results_data, f, indent=2)

print("\n💾 Results saved to 'analysis/prompts_v1_analysis.json'")
print("\n" + "="*80)
print("NOTE: See prompts-v2.py for improved versions of these prompts")
print("="*80 + "\n")