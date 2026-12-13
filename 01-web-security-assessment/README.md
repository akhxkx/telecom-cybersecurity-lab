# Web Application Security Assessment

## Overview

This project is part of my NovaTel Cybersecurity Lab portfolio.

I deployed OWASP Juice Shop in a local Docker environment and performed a basic web application security review using Burp Suite.

## Tools and Technologies

- OWASP Juice Shop
- Burp Suite Community Edition
- Docker Desktop
- Ubuntu 24.04 / WSL2
- Browser Developer Tools
- Git

## Assessment Scope

- HTTP request and response analysis
- REST API analysis
- HTTP security headers
- CORS policy review
- Authentication
- Client-side session management
- Authentication-dependent interface
- Error handling

## Lab Environment

![Application homepage](evidence/02-application-homepage.png)

## HTTP Traffic Analysis

![Burp Suite HTTP history](evidence/04-burp-http-history.png)

## Results

I documented several security controls and configuration observations. No exploitable vulnerabilities were confirmed during the basic manual checks.

The full report includes technical observations, screenshots, security recommendations, and assessment limitations.

## Documentation

- [Full Security Assessment Report](REPORT.md)
- [Screenshot Evidence](evidence/)

## Skills Practiced

- Web application security fundamentals
- HTTP and REST API analysis
- Burp Suite
- Docker and Linux troubleshooting
- Security risk assessment
- Technical documentation

## Disclaimer

Educational lab project. NovaTel is a fictional company.