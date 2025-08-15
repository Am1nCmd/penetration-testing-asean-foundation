# ASEAN Foundation Penetration Testing

This directory contains penetration testing files and results for the ASEAN Foundation website security assessment.

## Target
- **Website:** https://ada.aseanfoundation.org/course-detail/digital-safety-awareness-cyber-hygiene
- **Organization:** ASEAN Foundation
- **Course:** Digital Safety Awareness & Cyber Hygiene

## Directory Structure

```
penetration_testing_asean_foundation/
├── README.md                           # This file
├── README_PENETRATION_TESTING.md       # Detailed testing guide
├── penetration_testing_plan.md         # Testing methodology and plan
├── requirements.txt                     # Python dependencies
├── scripts/                            # Testing scripts
│   ├── reconnaissance_script.py        # Information gathering
│   ├── vulnerability_scanner.py        # Vulnerability assessment
│   └── advanced_payload_tester.py      # Payload testing
├── reports/                            # Test results and reports
│   ├── penetration_test_report.md      # Main test report
│   ├── penetration_test_report.json    # JSON format report
│   ├── reconnaissance_findings.json    # Reconnaissance results
│   ├── vulnerability_scan_results.json # Vulnerability scan data
│   └── advanced_test_results.json      # Advanced testing results
├── config/                             # Configuration files
└── logs/                              # Log files
```

## Quick Start

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Read the detailed testing guide:
   ```bash
   cat README_PENETRATION_TESTING.md
   ```

3. Review the testing plan:
   ```bash
   cat penetration_testing_plan.md
   ```

4. Check the main report:
   ```bash
   cat reports/penetration_test_report.md
   ```

## ⚠️ DISCLAIMER
**IMPORTANT:** This penetration testing is for educational and authorized security assessment purposes only. Ensure you have proper authorization before testing any production systems.