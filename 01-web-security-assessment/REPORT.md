# Web Application Security Assessment

**Project:** NovaTel Cybersecurity Lab  
**Target:** OWASP Juice Shop  
**Date:** December 10–11, 2026  
**Environment:** Local lab

## 1. Overview

I created this lab to practice web application security and learn how to analyze HTTP traffic using Burp Suite.

The main goal was to understand how a web application communicates with its backend, handles authentication, manages user sessions, and implements basic security controls.

## 2. Lab Environment

| Component | Technology |
|---|---|
| Operating system | Windows |
| Linux environment | Ubuntu 24.04 / WSL2 |
| Container platform | Docker Desktop |
| Web application | OWASP Juice Shop |
| HTTP proxy | Burp Suite Community Edition |
| Code editor | Visual Studio Code |
| Version control | Git |

The application was deployed locally at `http://localhost:3000`.

All testing was performed in my own lab using a test account. NovaTel is a fictional company created for this portfolio project.

### Deployment

![Docker container](evidence/01-docker-container.png)

![Application homepage](evidence/02-application-homepage.png)

## 3. HTTP Traffic Analysis

I used browser Developer Tools and Burp Suite to inspect HTTP requests and responses.

During the analysis, I reviewed HTTP methods, status codes, request parameters, and response headers.

![HTTP headers](evidence/03-http-response-headers.png)

![Burp Suite HTTP history](evidence/04-burp-http-history.png)

### Security Headers

| Header | Value | Purpose |
|---|---|---|
| X-Content-Type-Options | nosniff | Prevents MIME-sniffing |
| X-Frame-Options | SAMEORIGIN | Helps prevent clickjacking |
| Permissions-Policy | payment=(self) | Restricts access to the Payment API |

The application uses HTTP instead of HTTPS. This is acceptable for my local lab, but HTTPS should be used in production.

## 4. REST API Analysis

I inspected the following endpoint:

`GET /rest/products/search?q=`

The server returned `200 OK` and a JSON response containing product information, including:

- Product ID
- Product name
- Description
- Price
- Image reference

I did not find sensitive information in the reviewed part of the response.

![REST API response](evidence/05-rest-api-response.png)

## 5. CORS Analysis

I compared CORS headers from three different endpoints.

| Endpoint | Access-Control-Allow-Origin |
|---|---|
| `/rest/products/search` | `*` |
| `/rest/languages` | `*` |
| `/socket.io/` | `http://localhost:4200` |

The first two endpoints allow cross-origin reading of public data under the applicable CORS rules. The Socket.IO response specifies a particular origin.

A wildcard CORS policy is not necessarily a vulnerability. Its security impact depends on the data and functionality exposed by the endpoint.

![CORS analysis](evidence/06-cors-policy-analysis.png)

## 6. Authentication

I registered a test account and checked successful and unsuccessful login attempts.

| Action | HTTP method | Status code |
|---|---|---|
| Failed login | POST | 401 Unauthorized |
| Account registration | POST | 201 Created |
| Successful login | POST | 200 OK |

The application rejected invalid credentials and accepted valid credentials.

![Authentication analysis](evidence/07-authentication-analysis.png)

## 7. Session Management

I checked how the application behaves after logout.

After logging out, the account menu displayed the Login option again.

The client-side logout behavior worked as expected. Server-side token invalidation was not tested.

![Session management](evidence/08-session-management.png)

## 8. Authorization

I compared the account menu before and after authentication.

| Feature | Guest | Logged-in user |
|---|---|---|
| Product catalog | Available | Available |
| Account profile menu | Hidden | Visible |
| Orders & Payment | Hidden | Visible |
| Privacy & Security | Hidden | Visible |
| Logout | Hidden | Visible |

The interface changes depending on the user's authentication state.

However, hiding menu options does not prove that access control is enforced on the server.

![Authorization analysis](evidence/09-authorization-analysis.png)

## 9. Error Handling

I entered an incorrect password for the test account.

The application displayed the following message:

`Invalid email or password.`

The error message did not reveal database information, internal server paths, or stack traces.

Using a generic error message is a good security practice.

![Error handling](evidence/10-error-handling.png)

## 10. Security Observations

| Observation | Assessment |
|---|---|
| HTTP without encryption | Potential risk in production |
| Wildcard CORS | Informational |
| Security headers | Positive |
| Invalid credentials rejected | Positive |
| Client-side logout | Positive |
| Authentication-dependent interface | Informational |
| Generic login error | Positive |

No exploitable vulnerabilities were confirmed during these basic checks.

## 11. Recommendations

- Use HTTPS in production.
- Restrict CORS where necessary.
- Maintain appropriate security headers.
- Enforce access control on the server.
- Implement proper session expiration and token invalidation.
- Monitor failed authentication attempts.
- Avoid exposing sensitive information in API responses.

## 12. Challenges and Lessons Learned

During the lab, I encountered several technical issues:

- Docker permission errors in WSL.
- Docker Engine connection errors.
- Application connection errors when the container was not running.

I resolved these issues by updating Docker group permissions, starting Docker Desktop, and restarting the application container.

This helped me better understand Docker, Linux permissions, and local application troubleshooting.

I also learned how to use Burp Suite HTTP History, read JSON responses, interpret HTTP status codes, and distinguish security observations from confirmed vulnerabilities.

## 13. Limitations

This was a basic manual security review, not a full penetration test.

The following areas were not verified:

- Server-side access control
- Token expiration and invalidation
- Application source code
- Database security
- Comprehensive vulnerability testing

## 14. Conclusion

This project helped me gain practical experience with Docker, Burp Suite, HTTP traffic analysis, REST APIs, and basic web application security.

I documented my observations and collected screenshots to support the results.

The next step is to improve my skills in security log analysis, incident detection, and network security.
