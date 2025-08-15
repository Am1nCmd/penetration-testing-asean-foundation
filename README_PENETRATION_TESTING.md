# Penetration Testing Guide - ASEAN Foundation Website

## 🎯 Target
**Website:** https://ada.aseanfoundation.org/course-detail/digital-safety-awareness-cyber-hygiene  
**Organization:** ASEAN Foundation  
**Course:** Digital Safety Awareness & Cyber Hygiene

## ⚠️ DISCLAIMER
**IMPORTANT:** This penetration testing is for educational and authorized security assessment purposes only. Ensure you have proper authorization before testing any production systems.

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- Internet connection
- Proper authorization for testing

### Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Verify installation:**
   ```bash
   python run_penetration_test.py --check
   ```

## 📋 Step-by-Step Penetration Testing Process

### Phase 1: Information Gathering & Reconnaissance
**Script:** `reconnaissance_script.py`

**What it does:**
- WHOIS lookup and domain information
- DNS enumeration and subdomain discovery
- Technology stack identification
- Directory and file enumeration
- Security headers analysis

**Run manually:**
```bash
python reconnaissance_script.py
```

**Expected output:**
```
[+] Performing WHOIS lookup...
    Registrar: [Registrar Name]
    Creation Date: [Date]
[+] Enumerating DNS records...
    A: [IP Addresses]
    MX: [Mail Servers]
[+] Attempting subdomain discovery...
    Found: www.aseanfoundation.org (200)
[+] Identifying technology stack...
    Server: [Server Type]
    CMS: [CMS Type]
[+] Attempting directory enumeration...
    Found: /admin (403) - 1234 bytes
[+] Analyzing security headers...
    ❌ X-Frame-Options: Not set
    ✅ X-Content-Type-Options: nosniff
```

### Phase 2: Vulnerability Assessment
**Script:** `vulnerability_scanner.py`

**What it tests:**
- Cross-Site Scripting (XSS)
- SQL Injection
- Directory Traversal
- Open Redirects
- CSRF vulnerabilities
- Information disclosure
- CORS misconfiguration

**Run manually:**
```bash
python vulnerability_scanner.py
```

**Expected output:**
```
[+] Testing for XSS vulnerabilities...
    [VULNERABLE] XSS found in search parameter
[+] Testing for SQL Injection vulnerabilities...
    [VULNERABLE] SQL Injection found in id parameter
[+] Testing for Directory Traversal vulnerabilities...
[+] Testing for Open Redirect vulnerabilities...
[+] Testing for CSRF vulnerabilities...
    [VULNERABLE] CSRF vulnerability found in form: /login
[+] Testing for information disclosure...
    [VULNERABLE] Information disclosure found: /.env
[+] Testing for CORS misconfiguration...
    [VULNERABLE] CORS misconfiguration: Allow-Origin set to *
```

### Phase 3: Advanced Payload Testing
**Script:** `advanced_payload_tester.py`

**What it tests:**
- Advanced XSS payloads
- Complex SQL injection techniques
- File upload vulnerabilities
- Authentication bypass attempts

**Run manually:**
```bash
python advanced_payload_tester.py
```

**Expected output:**
```
[+] Testing advanced XSS payloads...
    [VULNERABLE] Advanced XSS: q = <svg onload=alert(1)>
[+] Testing advanced SQL injection payloads...
    [VULNERABLE] Advanced SQL Injection: id = ' UNION SELECT NULL--
[+] Testing file upload vulnerabilities...
    [FOUND] File upload endpoint: /upload
[+] Testing authentication bypass...
    [FOUND] Admin path accessible: /admin
```

## 🎯 Complete Automated Testing

### Run All Tests at Once
```bash
python run_penetration_test.py
```

This will execute all three phases automatically and generate comprehensive reports.

### Expected Complete Output
```
╔══════════════════════════════════════════════════════════════╗
║                    PENETRATION TESTING                      ║
║                ASEAN Foundation Website                     ║
╚══════════════════════════════════════════════════════════════╝

[*] Checking dependencies...
    ✅ requests
    ✅ dnspython
    ✅ python-whois
    ✅ beautifulsoup4
    ✅ lxml
[+] All dependencies are installed

[*] Starting comprehensive penetration testing...
[*] This process may take several minutes depending on the target response time.

============================================================
PHASE 1: RECONNAISSANCE & INFORMATION GATHERING
============================================================
[+] Performing WHOIS lookup...
[+] Enumerating DNS records...
[+] Attempting subdomain discovery...
[+] Identifying technology stack...
[+] Attempting directory enumeration...
[+] Analyzing security headers...
[+] Reconnaissance completed successfully

============================================================
PHASE 2: VULNERABILITY ASSESSMENT
============================================================
[+] Testing for XSS vulnerabilities...
[+] Testing for SQL Injection vulnerabilities...
[+] Testing for Directory Traversal vulnerabilities...
[+] Testing for Open Redirect vulnerabilities...
[+] Testing for CSRF vulnerabilities...
[+] Testing for information disclosure...
[+] Testing for CORS misconfiguration...
[+] Vulnerability scan completed successfully

============================================================
PHASE 3: ADVANCED PAYLOAD TESTING
============================================================
[+] Testing advanced XSS payloads...
[+] Testing advanced SQL injection payloads...
[+] Testing file upload vulnerabilities...
[+] Testing authentication bypass...
[+] Advanced testing completed successfully

============================================================
GENERATING FINAL REPORT
============================================================
[+] Comprehensive report saved to: penetration_test_report.json
[+] Markdown report saved to: penetration_test_report.md

============================================================
PENETRATION TESTING COMPLETED
============================================================
Total vulnerabilities found: 5
Critical: 1
High: 2
Medium: 2

Reports saved to:
  - penetration_test_report.json
  - penetration_test_report.md

[+] Penetration testing completed successfully!
```

## 📊 Generated Reports

### 1. JSON Report (`penetration_test_report.json`)
Comprehensive machine-readable report with all findings.

### 2. Markdown Report (`penetration_test_report.md`)
Human-readable report suitable for stakeholders and documentation.

### 3. Individual Phase Reports
- `reconnaissance_findings.json` - Phase 1 results
- `vulnerability_scan_results.json` - Phase 2 results  
- `advanced_test_results.json` - Phase 3 results

## 🔧 Customization

### Modify Target URL
Edit the `target` variable in any script:
```python
target = "https://your-target-website.com"
```

### Add Custom Payloads
Extend the payload lists in the testing scripts:
```python
custom_payloads = [
    'your_custom_payload_1',
    'your_custom_payload_2'
]
```

### Adjust Timeouts
Modify timeout values for slower targets:
```python
response = self.session.get(test_url, timeout=30)  # Increased from 10
```

## 🛡️ Security Considerations

### Rate Limiting
- The scripts include delays between requests
- Respect the target's rate limiting policies
- Consider using proxies for large-scale testing

### Legal Compliance
- Ensure you have written authorization
- Follow responsible disclosure practices
- Document all testing activities

### Data Protection
- Don't store sensitive information from targets
- Use secure connections (HTTPS)
- Follow data protection regulations

## 🚨 Troubleshooting

### Common Issues

1. **Import Errors**
   ```bash
   pip install -r requirements.txt
   ```

2. **Connection Timeouts**
   - Increase timeout values in scripts
   - Check network connectivity
   - Verify target URL accessibility

3. **Rate Limiting**
   - Add delays between requests
   - Use rotating user agents
   - Implement exponential backoff

4. **False Positives**
   - Verify findings manually
   - Check for WAF/IPS interference
   - Validate in different environments

## 📚 Additional Resources

### PayloadsAllTheThings Repository
- XSS payloads: `XSS Injection/` directory
- SQL injection: `SQL Injection/` directory
- File upload: `Upload Insecure Files/` directory

### OWASP Resources
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [OWASP Top 10](https://owasp.org/Top10/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)

### Tools Integration
- Burp Suite
- OWASP ZAP
- Nmap
- Nikto

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review error logs in generated files
3. Verify all dependencies are installed
4. Ensure proper authorization for testing

---

**Remember:** Always test responsibly and ethically. This framework is designed for authorized security assessments only.

