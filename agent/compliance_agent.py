def check_compliance(text):
    issues = []

    if "privacy" not in text.lower():
        issues.append("Missing Privacy section")

    if "security" not in text.lower():
        issues.append("Missing Security section")

    if "gdpr" not in text.lower():
        issues.append("GDPR compliance not mentioned")

    if len(issues) == 0:
        return "✅ Document is compliant."

    return "\n".join(issues)


if __name__ == "__main__":
    with open("data/extracted_text.txt", "r", encoding="utf-8") as file:
        text = file.read()

    result = check_compliance(text)
    print(result)

    with open("reports/compliance_report.txt", "w", encoding="utf-8") as report:
        report.write("Documentation Compliance Report\n")
        report.write("=" * 35 + "\n\n")
        report.write(result)

    print("Report saved in reports/compliance_report.txt")