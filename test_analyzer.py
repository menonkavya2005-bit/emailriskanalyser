
import csv
from analyser import analyze_email

# Five fictional test emails
test_emails = [
    {
        "id": "T001",
        "subject": "Weekly Greenfield Newsletter",
        "body": "Here are this week's gardening tips and updates.",
        "sender": "news@greenfield.example",
        "expected": "Low"
    },
    {
        "id": "T002",
        "subject": "URGENT: Your account is suspended",
        "body": "Act now! Your account is suspended. Verify now to restore access.",
        "sender": "alert@unknown.example",
        "expected": "High"
    },
    {
        "id": "T003",
        "subject": "Verify your account",
        "body": "Please share your OTP and password to complete verification.",
        "sender": "support@unknown.example",
        "expected": "High"
    },
    {
        "id": "T004",
        "subject": "Package delivery update",
        "body": "Track your package here: https://bit.ly/example123",
        "sender": "delivery@unknown.example",
        "expected": "Medium"
    },
    {
        "id": "T005",
        "subject": "QuickPay payment alert",
        "body": "Review your payment here: https://qu1ckpay.example/login",
        "sender": "notice@unknown.example",
        "expected": "High"
    }
]

results = []

print("\n========== EMAIL ANALYZER TEST ==========\n")

for mail in test_emails:

    result = analyze_email(
        mail["subject"],
        mail["body"],
        mail["sender"]
    )

    predicted = result["label"]
    expected = mail["expected"]

    passed = predicted == expected

    results.append({
        "id": mail["id"],
        "subject": mail["subject"],
        "expected": expected,
        "predicted": predicted,
        "score": result["score"],
        "passed": passed,
        "reasons": "; ".join(result["reasons"])
    })

    print("-----------------------------------------")
    print("Email ID:", mail["id"])
    print("Subject:", mail["subject"])
    print("Expected:", expected)
    print("Predicted:", predicted)
    print("Risk Score:", result["score"])
    print("Test:", "PASS" if passed else "FAIL")
    print("Reasons:")

    for reason in result["reasons"]:
        print("-", reason)

# Save results in CSV
with open("test_results.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "id", "subject", "expected", "predicted",
            "score", "passed", "reasons"
        ]
    )

    writer.writeheader()
    writer.writerows(results)

# Calculate test accuracy
passed_count = sum(item["passed"] for item in results)
total_count = len(results)

print("\n========== FINAL SUMMARY ==========")
print("Total Emails:", total_count)
print("Passed:", passed_count)
print("Failed:", total_count - passed_count)
print("Accuracy:", round((passed_count / total_count) * 100, 2), "%")

print("\nResults saved to test_results.csv")
