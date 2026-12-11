# Email Risk Analyzer

A Python-based cybersecurity project that analyzes emails and identifies potential phishing threats using rule-based detection and risk scoring.

## Project Overview

Phishing is a common cyberattack in which attackers use deceptive emails to trick users into revealing sensitive information, clicking suspicious links, or interacting with fraudulent websites.

The **Email Risk Analyzer** is designed to identify suspicious email characteristics and assign a risk level based on predefined security rules.

The analyzer classifies emails into three categories:

- **Low Risk:** No configured warning signs detected.
- **Medium Risk:** Some suspicious characteristics detected.
- **High Risk:** Multiple or significant warning signs detected.

## Features

- **Email Analysis:** Analyzes email subject, body, and sender.
- **Urgency Detection:** Identifies suspicious phrases such as "act now", "immediately", and "account suspended".
- **Sensitive Information Detection:** Detects references to passwords, OTPs, PINs, CVVs, and bank details.
- **URL Extraction:** Extracts links from email content.
- **URL Shortener Detection:** Identifies shortened URLs such as bit.ly and tinyurl.com.
- **IP Address Detection:** Flags URLs that use raw IP addresses.
- **Lookalike Domain Detection:** Identifies suspicious domains that imitate configured brand names.
- **Risk Scoring:** Assigns a numerical risk score and Low, Medium, or High classification.
- **Gmail Integration:** Connects to Gmail through IMAP to analyze retrieved emails.
- **CSV Reports:** Saves analysis results for further evaluation.

## Technologies Used

- Python 3
- Regular Expressions (re)
- CSV Module
- IMAP Library
- Email Library
- URL Parsing (urllib.parse)
- Gmail IMAP

## Project Structure

```text
mail-risk-analyser/
│
├── main.py
├── analyzer.py
├── test_analyzer.py
├── run_dataset.py
├── sample_emails.csv
├── test_results.csv
├── dataset_results.csv
└── README.md
```

## How It Works

The analyzer follows these steps:

1. Retrieves email information, including subject, sender, and body.
2. Searches for urgency-related words and phrases.
3. Checks for sensitive information-related terms.
4. Extracts URLs from the email.
5. Checks URLs for shortened links, raw IP addresses, and possible lookalike domains.
6. Calculates a cumulative risk score.
7. Assigns a risk classification.
8. Displays the reasons behind the classification.

## Risk Scoring System

| Detection Rule | Risk Points |
|---|---:|
| Urgent language | +2 |
| Sensitive information terms | +4 |
| URL shortener | +3 |
| Raw IP address | +4 |
| Possible lookalike domain | +6 |

### Risk Classification

| Risk Score | Classification |
|---|---|
| 0–2 | Low |
| 3–5 | Medium |
| 6 or above | High |

The score is capped at 100.

## Testing and Results

The analyzer was tested using five initial automated test cases and a separate dataset containing ten fictional emails.

### Initial Test Results

| Metric | Result |
|---|---:|
| Total test cases | 5 |
| Passed | 5 |
| Accuracy | 100% |

### Ten-Email Dataset Results

| Metric | Result |
|---|---:|
| Total emails | 10 |
| Correct predictions | 9 |
| Incorrect predictions | 1 |
| Accuracy | 90% |
| False alarms (Low classified as High) | 0 |
| Misses (High classified as Low) | 0 |

### Observation

One suspicious email (E008) received a Medium classification instead of the expected High classification.

Its risk score was 5, resulting from urgency-related language and a shortened URL. This highlights a limitation of the current scoring thresholds and provides an opportunity for future improvement.

*These results are based on small, fictional datasets and do not represent real-world detection accuracy.*

## Installation and Execution

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd mail-risk-analyser
```

### 3. Run the automated tests

```bash
python test_analyzer.py
```

### 4. Analyze the fictional email dataset

```bash
python run_dataset.py
```

The generated results are saved in `dataset_results.csv`.

### 5. Gmail Integration (Optional)

The project can connect to Gmail using IMAP.

For Gmail authentication, use a Google App Password stored in an environment variable. Never hardcode or upload passwords, app passwords, or personal email data to GitHub.

## Limitations

- The analyzer uses predefined rules rather than machine learning.
- New phishing techniques may not be detected.
- Legitimate emails containing urgent language may receive elevated risk scores.
- Lookalike domain detection uses basic pattern matching.
- A Medium classification does not necessarily indicate a genuine phishing attempt.
- Testing on fictional emails cannot establish real-world accuracy.

## Future Enhancements

- Machine learning-based phishing classification.
- Advanced domain similarity detection.
- Improved URL reputation analysis.
- Attachment risk analysis.
- Email header analysis.
- Graphical user interface.
- More extensive testing with diverse datasets.

## Disclaimer

This project is developed for educational and cybersecurity awareness purposes. It is a rule-based screening tool and should not be treated as a replacement for professional email security systems.

## Author

Developed as a cybersecurity learning and internship project.