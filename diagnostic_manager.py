import json
import re

from prompts import (
    build_extraction_prompt,
    build_ddr_prompt
)


def extract_json(text: str) -> str:
    """
    Extract JSON object from LLM output safely
    """
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if not match:
        raise ValueError("No JSON found in LLM output")

    return match.group()


class DiagnosticManager:

    def __init__(self, llm):
        self.llm = llm


  
    # Stage 1: Evidence Extraction
  
    def extract_structured_data(
        self,
        inspection_text: str,
        thermal_stats: dict
    ):

        prompt = build_extraction_prompt(
            inspection_text,
            thermal_stats
        )

        raw = self.llm.generate(prompt)

        json_text = extract_json(raw)

        try:
            data = json.loads(json_text)
        except Exception as e:
            raise ValueError("JSON parsing failed: " + str(e))


        # Basic schema check
        if "areas" not in data:
            raise ValueError("Invalid extraction format: missing areas")

        if "missing_info" not in data:
            data["missing_info"] = []

        if "conflicts" not in data:
            data["conflicts"] = []


        # Normalize area names
        for area in data["areas"]:
            area["name"] = area.get("name", "").strip()


        # Attach thermal stats explicitly
        data["thermal_summary"] = thermal_stats

        return data


    # Stage 2: Validation Layer

    def validate_data(self, data: dict, inspection_text: str):

        # Prevent false "missing" claims
        known_identifiers = [
            "Flat No. 103",
            "Flat No. 203"
        ]

        for ident in known_identifiers:
            if ident in inspection_text:
                if ident in data["missing_info"]:
                    data["missing_info"].remove(ident)


        # If thermal exists but ignored → conflict
        if data.get("thermal_summary", {}).get("samples", 0) > 0:

            used = False

            for area in data["areas"]:
                for t in area.get("thermal_findings", []):
                    if "°C" in t:
                        used = True

            if not used:
                data["conflicts"].append(
                    "Thermal readings available but not directly mapped to specific areas."
                )


        # Deduplicate missing info
        data["missing_info"] = list(set(data["missing_info"]))


        # Deduplicate conflicts
        data["conflicts"] = list(set(data["conflicts"]))


        return data


    # Stage 3: DDR Generation

    def generate_ddr(self, validated_data: dict):

        prompt = build_ddr_prompt(validated_data)

        response = self.llm.generate(prompt)

        return response.strip()



    # Orchestrator

    def run_pipeline(
        self,
        inspection_text: str,
        thermal_stats: dict
    ):

        # 1. Extract evidence
        data = self.extract_structured_data(
            inspection_text,
            thermal_stats
        )

        # 2. Validate + sanitize
        data = self.validate_data(
            data,
            inspection_text
        )

        # 3. Generate DDR
        report = self.generate_ddr(data)

        return report
