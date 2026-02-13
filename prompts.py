def build_extraction_prompt(inspection, thermal):

    return f"""
You are a building inspection analyst.

Rules:
- Return ONLY valid JSON.
- Do NOT write explanations.
- Do NOT use markdown.
- Do NOT add text before or after JSON.
- If missing info, write "Not Available".
- Use the thermal summary to identify moisture/cold spot patterns.

Analyze the documents below.

INSPECTION REPORT:
{inspection}

THERMAL ANALYSIS SUMMARY:
{thermal}

Return JSON in this EXACT format:

{{
  "areas": [
    {{
      "name": "",
      "issues": [],
      "thermal_findings": [],
      "possible_causes": []
    }}
  ],
  "conflicts": [],
  "missing_info": []
}}
"""
def build_ddr_prompt(structured_data):

    return f"""
You are generating a professional building inspection report.

CRITICAL RULES:
- Use ONLY bullet points.
- Do NOT write paragraphs.
- Keep each point under 2 lines.
- Use simple language.
- Do NOT add information not present.
- If unknown → write "Not Available".

Use this format strictly.

DATA:
{structured_data}

Generate report in this structure:

1. Property Issue Summary
- • Issue → Evidence → Impact

2. Area-wise Observations
For each area:
- • Area Name
  - Issue:
  - Thermal Evidence:
  - Impact:

3. Probable Root Cause
- • Cause → Supporting Evidence

4. Severity Assessment (with reasoning)
- • Level:
- • Reason:

5. Recommended Actions
- • Action → Related Issue

6. Additional Notes
- • Important observation

7. Missing or Unclear Information
- • Item → Reason

Do NOT write explanations outside bullets.
"""

