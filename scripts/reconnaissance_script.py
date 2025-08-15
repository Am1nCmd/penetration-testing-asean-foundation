#!/usr/bin/env python3
"""
Reconnaissance Script for ASEAN Foundation Website
Target: https://ada.aseanfoundation.org/course-detail/digital-safety-awareness-cyber-hygiene
"""

import requests
import dns.resolver
import whois
import subprocess
import json
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
import time

class WebsiteReconnaissance:
    def __init__(self, target_url):
        self.target_url = target_url
        self.domain = urlparse(target_url).netloc
        self.base_url = f"https://{self.domain}"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        self.findings = {}

    def whois_lookup(self):
        """Perform WHOIS lookup on the domain"""
        print("[+] Performing WHOIS lookup...")
        try:
            w = whois.whois(self.domain)
            self.findings['whois'] = {
                'registrar': w.registrar,
                'creation_date': str(w.creation_date),
                'expiration_date': str(w.expiration_date),
                'name_servers': w.name_servers
            }
            print(f"    Registrar: {w.registrar}")
            print(f"    Creation Date: {w.creation_date}")
        except Exception as e:
            print(f"    Error in WHOIS lookup: {e}")

    def dns_enumeration(self):
        """Enumerate DNS records"""
        print("[+] Enumerating DNS records...")
        record_types = ['A', 'AAAA', 'MX', 'NS', 'TXT', 'SOA']
        
        for record_type in record_types:
            try:
                answers = dns.resolver.resolve(self.domain, record_type)
                self.findings[f'dns_{record_type.lower()}'] = [str(rdata) for rdata in answers]
                print(f"    {record_type}: {[str(rdata) for rdata in answers]}")
            except Exception as e:
                print(f"    {record_type}: No records found")

    def subdomain_discovery(self):
        """Attempt to discover subdomains"""
        print("[+] Attempting subdomain discovery...")
        common_subdomains = [
            'www', 'api', 'admin', 'dev', 'test', 'staging', 'mail', 'ftp',
            'blog', 'forum', 'support', 'help', 'docs', 'cdn', 'static'
        ]
        
        discovered_subdomains = []
        for subdomain in common_subdomains:
            try:
                test_url = f"https://{subdomain}.{self.domain}"
                response = self.session.get(test_url, timeout=5)
                if response.status_code < 400:
                    discovered_subdomains.append(subdomain)
                    print(f"    Found: {subdomain}.{self.domain} ({response.status_code})")
            except:
                pass
        
        self.findings['subdomains'] = discovered_subdomains

    def technology_stack_identification(self):
        """Identify technologies used by the website"""
        print("[+] Identifying technology stack...")
        try:
            response = self.session.get(self.target_url)
            headers = response.headers
            html_content = response.text
            
            # Check for common technology indicators
            tech_indicators = {
                'server': headers.get('Server', 'Unknown'),
                'powered_by': headers.get('X-Powered-By', 'Not specified'),
                'framework': None,
                'cms': None,
                'javascript_frameworks': []
            }
            
            # Check for common frameworks
            if 'wordpress' in html_content.lower():
                tech_indicators['cms'] = 'WordPress'
            elif 'drupal' in html_content.lower():
                tech_indicators['cms'] = 'Drupal'
            elif 'joomla' in html_content.lower():
                tech_indicators['cms'] = 'Joomla'
            
            # Check for JavaScript frameworks
            if 'react' in html_content.lower():
                tech_indicators['javascript_frameworks'].append('React')
            if 'angular' in html_content.lower():
                tech_indicators['javascript_frameworks'].append('Angular')
            if 'vue' in html_content.lower():
                tech_indicators['javascript_frameworks'].append('Vue.js')
            
            self.findings['technology_stack'] = tech_indicators
            print(f"    Server: {tech_indicators['server']}")
            print(f"    Powered By: {tech_indicators['powered_by']}")
            print(f"    CMS: {tech_indicators['cms']}")
            print(f"    JS Frameworks: {tech_indicators['javascript_frameworks']}")
            
        except Exception as e:
            print(f"    Error in technology identification: {e}")

    def directory_enumeration(self):
        """Attempt to discover directories and files"""
        print("[+] Attempting directory enumeration...")
        common_directories = [
            '/admin', '/api', '/backup', '/config', '/database', '/db',
            '/files', '/images', '/includes', '/js', '/css', '/uploads',
            '/temp', '/tmp', '/logs', '/error', '/debug', '/test',
            '/robots.txt', '/sitemap.xml', '/.env', '/.git', '/.htaccess'
        ]
        
        discovered_directories = []
        for directory in common_directories:
            try:
                test_url = urljoin(self.base_url, directory)
                response = self.session.get(test_url, timeout=5)
                if response.status_code < 400:
                    discovered_directories.append({
                        'path': directory,
                        'status_code': response.status_code,
                        'size': len(response.content)
                    })
                    print(f"    Found: {directory} ({response.status_code}) - {len(response.content)} bytes")
            except:
                pass
        
        self.findings['directories'] = discovered_directories

    def security_headers_analysis(self):
        """Analyze security headers"""
        print("[+] Analyzing security headers...")
        try:
            response = self.session.get(self.target_url)
            headers = response.headers
            
            security_headers = {
                'X-Frame-Options': headers.get('X-Frame-Options', 'Not set'),
                'X-Content-Type-Options': headers.get('X-Content-Type-Options', 'Not set'),
                'X-XSS-Protection': headers.get('X-XSS-Protection', 'Not set'),
                'Strict-Transport-Security': headers.get('Strict-Transport-Security', 'Not set'),
                'Content-Security-Policy': headers.get('Content-Security-Policy', 'Not set'),
                'Referrer-Policy': headers.get('Referrer-Policy', 'Not set')
            }
            
            self.findings['security_headers'] = security_headers
            
            for header, value in security_headers.items():
                status = "✅" if value != "Not set" else "❌"
                print(f"    {status} {header}: {value}")
                
        except Exception as e:
            print(f"    Error in security headers analysis: {e}")

    def run_full_reconnaissance(self):
        """Run all reconnaissance methods"""
        print(f"[*] Starting reconnaissance on: {self.target_url}")
        print("=" * 60)
        
        self.whois_lookup()
        print()
        
        self.dns_enumeration()
        print()
        
        self.subdomain_discovery()
        print()
        
        self.technology_stack_identification()
        print()
        
        self.directory_enumeration()
        print()
        
        self.security_headers_analysis()
        print()
        
        # Save findings to file
        with open('reconnaissance_findings.json', 'w') as f:
            json.dump(self.findings, f, indent=2)
        
        print("=" * 60)
        print(f"[+] Reconnaissance completed. Findings saved to: reconnaissance_findings.json")
        
        return self.findings

if __name__ == "__main__":
    target = "https://ada.aseanfoundation.org/course-detail/digital-safety-awareness-cyber-hygiene"
    recon = WebsiteReconnaissance(target)
    findings = recon.run_full_reconnaissance()

