from extractor import ReportExtractor
from llm_engine import LLMEngine
from diagnostic_manager import DiagnosticManager


def main():

    extractor = ReportExtractor()
    llm = LLMEngine()
    manager = DiagnosticManager(llm)

    inspection = extractor.extract_text(
        "samples/Sample Report.pdf"
    )
    thermal_stats = extractor.extract_thermal_stats(
        "samples/Thermal Images.pdf"
    )

    
    print("\nTHERMAL STATS:")
    print(thermal_stats)


    report = manager.run_pipeline(
        inspection, thermal_stats
    )


    with open("output/ddr_report.txt", "w", encoding="utf-8") as f:
        f.write(report)

    print("DDR generated → output/ddr_report.txt")


if __name__ == "__main__":
    main()
