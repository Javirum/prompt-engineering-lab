# Prompt Engineering Lab

A comprehensive, hands-on lab for learning prompt engineering techniques through iterative testing and measurable improvements. This project demonstrates the journey from basic prompts to advanced techniques like few-shot learning and Chain-of-Thought reasoning.

## 📋 Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Setup](#setup)
- [How to Run](#how-to-run)
- [Lab Progression](#lab-progression)
- [Key Learnings](#key-learnings)
- [Results Summary](#results-summary)

## 🎯 Overview

This lab demonstrates prompt engineering best practices through three different tasks:
1. **Sentiment Analysis** - Classifying customer messages
2. **Product Description** - Generating marketing content
3. **Data Extraction** - Extracting structured information from text

Each task goes through **three iterations** of improvement:
- **V1**: Basic prompts with no constraints
- **V2**: Added structure and explicit constraints
- **V3**: Advanced techniques (few-shot examples, Chain-of-Thought)

## 📁 Project Structure

```
prompt-engineering-lab/
├── README.md                      # This file
├── .env                           # OpenAI API key (create this)
├── helpers.py                     # Utility functions
│
├── prompts_v1.py                  # V1: Original prompts + 15-run analysis
├── prompts_v2.py                  # V2: Constraints + V1 vs V2 comparison
├── prompts_v3.py                  # V3: Few-shot/CoT + V1 vs V3 comparison
│
├── prompts-variations-test.py     # Tests V3 on edge cases
├── final_evaluation.py            # Comprehensive V1 vs V2 vs V3 comparison
│
└── analysis/                      # All JSON results
    ├── README.md                  # Documentation of results
    ├── prompts_v1_analysis.json
    ├── v1_vs_v2_analysis.json
    ├── v1_vs_v3_analysis.json
    ├── variation_test_results.json
    └── final_evaluation.json
```

## 🛠️ Setup

### Prerequisites

- Python 3.7+
- OpenAI API key

### Installation

1. **Clone or download this repository**

2. **Install dependencies**
   ```bash
   pip install openai python-dotenv
   ```

3. **Set up your OpenAI API key**

   Create a `.env` file in the project root:
   ```bash
   echo "OPENAI_API_KEY=your-api-key-here" > .env
   ```

4. **Verify setup**
   ```bash
   python3 -c "from helpers import call_openai; print('✓ Setup complete!')"
   ```

## 🚀 How to Run

### Quick Start (Recommended Order)

Run the scripts in this order to follow the complete lab progression:

```bash
# 1. Test original prompts and see failure analysis
python3 prompts_v1.py

# 2. Test improved prompts with constraints (V2)
python3 prompts_v2.py

# 3. Test advanced prompts with few-shot/CoT (V3)
python3 prompts_v3.py

# 4. Test V3 prompts on edge cases
python3 prompts-variations-test.py

# 5. Run comprehensive comparison of all versions
python3 final_evaluation.py
```

### Individual Scripts

#### 1. **V1: Original Prompts** (`prompts_v1.py`)
```bash
python3 prompts_v1.py
```
- **What it does**: Tests basic prompts 15 times each
- **Output**: `analysis/prompts_v1_analysis.json`
- **Shows**: Poor consistency (~26.7% average)
- **Duration**: ~5-7 minutes

#### 2. **V2: Improved Prompts** (`prompts_v2.py`)
```bash
python3 prompts_v2.py
```
- **What it does**: Tests V2 prompts + compares with V1
- **Output**: `analysis/v1_vs_v2_analysis.json`
- **Shows**: +40% consistency improvement
- **Duration**: ~10-12 minutes

#### 3. **V3: Advanced Prompts** (`prompts_v3.py`)
```bash
python3 prompts_v3.py
```
- **What it does**: Tests V3 prompts + compares with V1
- **Techniques**: Few-shot examples, Chain-of-Thought
- **Output**: `analysis/v1_vs_v3_analysis.json`
- **Shows**: Impact of advanced techniques
- **Duration**: ~10-12 minutes

#### 4. **Variation Testing** (`prompts-variations-test.py`)
```bash
python3 prompts-variations-test.py
```
- **What it does**: Tests V3 on 24 different variations
- **Tests**: Sarcasm, missing data, different products, etc.
- **Output**: `analysis/variation_test_results.json`
- **Shows**: Edge case performance
- **Duration**: ~3-5 minutes

#### 5. **Final Evaluation** (`final_evaluation.py`)
```bash
python3 final_evaluation.py
```
- **What it does**: Comprehensive comparison of all versions
- **Runs**: 15 iterations × 9 prompts = 135 API calls
- **Output**: `analysis/final_evaluation.json`
- **Shows**: Complete improvement metrics
- **Duration**: ~15-20 minutes

## 📚 Lab Progression

### Part 1: Understanding the Problem
**Script**: `prompts_v1.py`

- Test basic prompts
- Identify failure patterns
- Document inconsistencies

**Key Finding**: V1 prompts show only 26.7% average consistency

### Part 2: Adding Structure
**Script**: `prompts_v2.py`

Improvements:
- ✅ Explicit output format requirements
- ✅ Length constraints
- ✅ Clear instructions
- ✅ Structured field names

**Result**: Consistency improved to 66.7% (+40%)

### Part 3: Advanced Techniques
**Script**: `prompts_v3.py`

Techniques added:
- 🎯 **Few-Shot Learning**: 2-3 examples showing exact format
- 🧠 **Chain-of-Thought**: Step-by-step reasoning
- 📝 **Combined Approach**: Examples + structure

**Result**: Further improvements in specific tasks

### Part 4: Variation Testing
**Script**: `prompts-variations-test.py`

Tests 24 variations:
- 8 sentiment variations (sarcasm, questions, extremes)
- 8 extraction variations (missing data, informal language)
- 8 product variations (different products, prices)

**Purpose**: Identify edge cases and weaknesses

### Part 5: Final Evaluation
**Script**: `final_evaluation.py`

Complete comparison:
- All 3 versions tested side-by-side
- Improvement metrics calculated
- Best practices documented
- Recommendations generated

## 🎓 Key Learnings

### What Works Best

1. **Few-Shot Examples > Instructions**
   - Sentiment analysis: 100% consistency with 3 examples
   - More effective than lengthy instructions

2. **Explicit Constraints Reduce Variability**
   - Single-word requirements work perfectly
   - Structured field names enforce consistency

3. **Chain-of-Thought Improves Reasoning**
   - Data extraction: 93.3% consistency with CoT
   - Helps with complex information parsing

4. **Structure Matters for Creative Tasks**
   - Product descriptions: Structure helps, content still varies
   - 3-paragraph format shows 150-200% improvement

### Prompt Engineering Principles

✅ **Start simple, iterate based on data**
✅ **Measure everything - consistency is key**
✅ **Use examples when possible**
✅ **Be explicit about format requirements**
✅ **Test variations to ensure robustness**

## 📊 Results Summary

### Sentiment Analysis
| Version | Unique Responses | Consistency | Technique |
|---------|-----------------|-------------|-----------|
| V1      | 9-11            | 46.7%       | None      |
| V2      | 1               | 100.0%      | Constraints |
| V3      | 1               | 100.0%      | Few-Shot  |

**Winner**: V3 (Few-shot examples) - Perfect consistency

### Data Extraction
| Version | Unique Responses | Consistency | Technique |
|---------|-----------------|-------------|-----------|
| V1      | 12              | 26.7%       | None      |
| V2      | 2               | 93.3%       | Structure |
| V3      | 1-2             | 93.3%+      | CoT       |

**Winner**: V2/V3 (Structure + CoT) - Excellent consistency

### Product Description
| Version | Unique Responses | Consistency | Technique |
|---------|-----------------|-------------|-----------|
| V1      | 15              | 6.7%        | None      |
| V2      | 15              | 6.7%        | Constraints |
| V3      | 10-12           | 20-30%      | Few-Shot  |

**Winner**: V3 (Examples) - Moderate improvement

*Note: Product descriptions remain creative by nature, full consistency not expected*

### Overall Improvement
- **V1 → V2**: +40% average consistency
- **V1 → V3**: Varies by task, best for sentiment/extraction
- **Total unique responses**: 36 → 18 (50% reduction)

## 🔍 Understanding the Results

### JSON Output Files

All results are saved in `analysis/` with detailed metrics:

```json
{
  "unique_responses": 1,
  "consistency_percentage": 100.0,
  "avg_length": 8,
  "response_counts": {
    "positive": 15
  },
  "all_responses": ["positive", "positive", ...]
}
```

**Key Metrics**:
- `unique_responses`: Fewer is better (more consistent)
- `consistency_percentage`: Higher is better
- `response_counts`: Shows frequency of each response

### Reading the Output

When running scripts, look for:

✅ **High consistency %** (80%+)
✅ **Low unique responses** (1-3)
✅ **Predictable patterns**

⚠️ **Low consistency %** (<50%)
⚠️ **High unique responses** (10+)
⚠️ **Unexpected variations**

## 🛟 Troubleshooting

### "No module named 'openai'"
```bash
pip install openai python-dotenv
```

### "API key not found"
- Verify `.env` file exists in project root
- Check `OPENAI_API_KEY=` is set correctly
- No quotes needed around the API key

### Scripts taking too long
- Normal: Each 15-run test takes 5-10 minutes
- `final_evaluation.py` runs 135 API calls (~15-20 min)
- Consider reducing `num_runs` in helper functions for testing

### Rate limit errors
- OpenAI has rate limits on API calls
- Wait a few minutes between runs
- Or reduce the number of runs temporarily

## 📖 Further Reading

- [OpenAI Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)
- [Few-Shot Learning](https://en.wikipedia.org/wiki/Few-shot_learning)
- [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903)

## 📝 License

This project is for educational purposes.

## 🤝 Contributing

This is a lab project, but feel free to:
- Add new task types
- Test different models
- Experiment with other techniques
- Share your results!

---

**Happy Prompt Engineering!** 🚀

*Built with Claude Sonnet 4.5*
