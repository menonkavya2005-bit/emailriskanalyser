
import csv
from analyser import analyze_email

input_file = "sample_emails.csv"
output_file = "dataset_results.csv"

results = []

with open(input_file, "r", encoding="utf-8", newline="") as file:

    reader = csv.DictReader(file)

    for mail in reader:

        result = analyze_email(
            mail["subject"],
            mail["body"],
            mail["sender"]
        )

        results.append({
            "id": mail["id"],
            "subject": mail["subject"],
            "expected": mail["expected"],
            "predicted": result["label"],
            "score": result["score"],
            "reasons": "; ".join(result["reasons"])
        })

        print("\n----------------------------")
        print("Email ID:", mail["id"])
        print("Subject:", mail["subject"])
        print("Expected:", mail["expected"])
        print("Predicted:", result["label"])
        print("Risk Score:", result["score"])
        print("Reasons:")

        for reason in result["reasons"]:
            print("-", reason)


# Save results in CSV
with open(output_file, "w", encoding="utf-8", newline="") as file:

    fieldnames = [
        "id",
        "subject",
        "expected",
        "predicted",
        "score",
        "reasons"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(results)


# Calculate evaluation statistics
total = len(results)

correct = sum(
    1 for item in results
    if item["expected"] == item["predicted"]
)

false_alarms = sum(
    1 for item in results
    if item["expected"] == "Low"
    and item["predicted"] == "High"
)

misses = sum(
    1 for item in results
    if item["expected"] == "High"
    and item["predicted"] == "Low"
)

print("\n========== DATASET SUMMARY ==========")
print("Total emails:", total)
print("Correct predictions:", correct)
print("Incorrect predictions:", total - correct)
print("Accuracy:", round(correct / total * 100, 2), "%")
print("False alarms:", false_alarms)
print("Misses:", misses)

print("\nResults saved to", output_file)
