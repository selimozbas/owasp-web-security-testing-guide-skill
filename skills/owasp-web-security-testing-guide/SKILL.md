---
name: owasp-web-security-testing-guide
description: OWASP Web Security Testing Guide (WSTG) — the full OWASP methodology for web application and API penetration testing, packaged as a skill. Use it to plan, run, and report authorized security tests of web apps, REST/GraphQL/gRPC APIs, and WebAssembly front ends, test case by test case (WSTG-INFO, CONF, IDNT, ATHN, ATHZ, SESS, INJT, ERRH, CRYP, BUSL, CLNT, APIT, WASM). Use this skill whenever the user mentions OWASP WSTG, the Web Security Testing Guide, a WSTG test ID (e.g. WSTG-ATHN-03), a web pentest, security assessment, bug bounty hunting, a test plan or checklist for a web app, or asks how to test for a specific web vulnerability such as XSS, SQL injection, SSRF, IDOR/BOLA, CSRF, JWT, OAuth/OIDC/SAML, session handling, request smuggling, cache poisoning, CORS, or business logic flaws, even if they don't name OWASP.
license: CC-BY-SA-4.0 (content from the OWASP Web Security Testing Guide)
---

# OWASP Web Security Testing Guide (WSTG)

This skill bundles the OWASP Web Security Testing Guide: every test case, its objectives, how to test, and remediation notes, under `references/`. The guide is large (about 1.8 MB), so read only the files a task needs, using the test index at the end of this file.

## Before testing anything live

The WSTG describes techniques that can damage systems or expose data when pointed at the wrong target. Before you send any request to a live system, make sure the user has authorization to test it (their own app, a lab, a signed engagement, or a bug bounty whose scope includes the target). If scope is unclear, ask. Respect rules of engagement: rate limits, out-of-scope hosts, no destructive payloads in production, no access to real users' data beyond what is needed to prove a finding.

Reading the guide, writing test plans, reviewing source code, and explaining a vulnerability need no such check.

## How to work with the guide

1. **Work out the task.** Common shapes:
   - *Full assessment / test plan* — cover all categories that apply to the target.
   - *One vulnerability or test ID* — go straight to that test's file.
   - *Code review (white-box)* — map the code's features (login, file upload, templates, queries, redirects) to the matching tests, then read each test's "How to Test" and "Remediation" to know what to look for in code.
   - *Reporting* — use `references/18-Reporting/`.
2. **Find the tests.** Use the index below. Each test file follows the same structure: Summary, Test Objectives, How to Test, Remediation, Tools, References. For whole-category context read that chapter's `README.md`.
3. **Read the test file before acting.** Don't test from memory: the guide has specific variants (e.g. per-database SQL injection in `04.1`–`04.7`, OAuth client vs. authorization server) that are easy to miss.
4. **Fit the tests to the target.** Skip what can't apply (no WebSockets → skip WSTG-CLNT-09) and say so, so coverage stays explicit.
5. **Record results per test ID** using the reporting format below.

### Planning a full assessment

Follow the guide's natural order, because each phase feeds the next:

1. Information gathering (WSTG-INFO) — fingerprint, map entry points and execution paths.
2. Configuration and deployment (WSTG-CONF) and cryptography (WSTG-CRYP).
3. Identity, authentication, authorization, session (WSTG-IDNT, ATHN, ATHZ, SESS).
4. Input handling (WSTG-INJT), error handling (WSTG-ERRH).
5. Business logic (WSTG-BUSL), client side (WSTG-CLNT).
6. APIs (WSTG-APIT) and WebAssembly (WSTG-WASM) when present.

`references/checklist.md` lists every test with its objectives and a status column; copy it to the user's workspace as a tracking sheet when they want one.

Methodology background lives in `references/03-The_OWASP_Testing_Framework/` (including `2-Human-AI_Collaborative_Testing.md`, on keeping a human in charge of scope and validating AI-generated findings) and `references/04-Introduction_and_Objectives/README.md`.

## Reporting findings

Reference findings by WSTG ID. The guide recommends a version-pinned form when the version matters, e.g. `WSTG-v42-INFO-02`; for this build (v5.0 development) plain IDs such as `WSTG-INFO-02` are fine. For each finding give:

```markdown
### <Short title> (WSTG-XXXX-NN)
- **Severity:** Critical / High / Medium / Low / Info, with the reasoning (likelihood x impact)
- **Affected:** URL, parameter, endpoint, or code location
- **Description:** what is wrong and why it matters
- **Steps to reproduce:** exact requests or actions, with evidence
- **Remediation:** from the test file's Remediation section, adapted to the stack
- **References:** the WSTG test, plus CWE / OWASP Top 10 where useful
```

Mark anything not yet confirmed by hand as unverified. Full report structure: `references/18-Reporting/01-Reporting_Structure.md`.

## Other useful references

- `references/19-Appendix/B-Testing_Tools_Resource.md` — tools by category
- `references/19-Appendix/D-Fuzzing.md`, `E-Encoded_Injection.md` — payload and encoding techniques
- `references/19-Appendix/F-Leveraging_Dev_Tools.md` — browser dev tools for testing
- `references/19-Appendix/G-Penetration_Testing_Methodologies.md` — how WSTG relates to PTES, OSSTMM, etc.

## Test index

Paths are relative to this skill's folder.

<!-- BEGIN GENERATED TEST INDEX -->

### WSTG-INFO — Information Gathering

| ID | Test | File |
|---|---|---|
| WSTG-INFO-01 | Conduct Search Engine Reconnaissance for Information Leakage | `references/05-Information_Gathering/01-Conduct_Search_Engine_Reconnaissance_for_Information_Leakage.md` |
| WSTG-INFO-02 | Fingerprint Web Server | `references/05-Information_Gathering/02-Fingerprint_Web_Server.md` |
| WSTG-INFO-03 | Review Webserver Metafiles for Information Leakage | `references/05-Information_Gathering/03-Review_Webserver_Metafiles_for_Information_Leakage.md` |
| WSTG-INFO-04 | Attack Surface Identification | `references/05-Information_Gathering/04-Attack_Surface_Identification.md` |
| WSTG-INFO-05 | Review Web Page Content for Information Leakage | `references/05-Information_Gathering/05-Review_Web_Page_Content_for_Information_Leakage.md` |
| WSTG-INFO-06 | Identify Application Entry Points | `references/05-Information_Gathering/06-Identify_Application_Entry_Points.md` |
| WSTG-INFO-07 | Map Execution Paths Through Application | `references/05-Information_Gathering/07-Map_Execution_Paths_Through_Application.md` |
| WSTG-INFO-08 | Fingerprint Web Application Framework | `references/05-Information_Gathering/08-Fingerprint_Web_Application_Framework.md` |
| WSTG-INFO-09 | Map Application Architecture | `references/05-Information_Gathering/09-Map_Application_Architecture.md` |

### WSTG-CONF — Configuration and Deployment Management

| ID | Test | File |
|---|---|---|
| WSTG-CONF-01 | Network Infrastructure Configuration | `references/06-Configuration_and_Deployment_Management/01-Network_Infrastructure_Configuration.md` |
| WSTG-CONF-02 | Application Platform Configuration | `references/06-Configuration_and_Deployment_Management/02-Application_Platform_Configuration.md` |
| WSTG-CONF-03 | Review Old Backup and Unreferenced Files for Sensitive Information | `references/06-Configuration_and_Deployment_Management/03-Review_Old_Backup_and_Unreferenced_Files_for_Sensitive_Information.md` |
| WSTG-CONF-04 | Enumerate Infrastructure and Application Admin Interfaces | `references/06-Configuration_and_Deployment_Management/04-Enumerate_Infrastructure_and_Application_Admin_Interfaces.md` |
| WSTG-CONF-05 | HTTP Methods | `references/06-Configuration_and_Deployment_Management/05-HTTP_Methods.md` |
| WSTG-CONF-06 | HTTP Strict Transport Security | `references/06-Configuration_and_Deployment_Management/06-HTTP_Strict_Transport_Security.md` |
| WSTG-CONF-07 | File Permissions | `references/06-Configuration_and_Deployment_Management/07-File_Permissions.md` |
| WSTG-CONF-08 | Subdomain Takeover | `references/06-Configuration_and_Deployment_Management/08-Subdomain_Takeover.md` |
| WSTG-CONF-09 | Cloud Storage | `references/06-Configuration_and_Deployment_Management/09-Cloud_Storage.md` |
| WSTG-CONF-10 | Content Security Policy | `references/06-Configuration_and_Deployment_Management/10-Content_Security_Policy.md` |
| WSTG-CONF-11 | Path Confusion | `references/06-Configuration_and_Deployment_Management/11-Path_Confusion.md` |
| WSTG-CONF-12 | Additional Browser Security Controls | `references/06-Configuration_and_Deployment_Management/12-Additional_Browser_Security_Controls.md` |
| WSTG-CONF-13 | Feature Flag Security Bypass | `references/06-Configuration_and_Deployment_Management/13-Feature_Flag_Security_Bypass.md` |
| WSTG-CONF-14 | Web Cache Poisoning | `references/06-Configuration_and_Deployment_Management/14-Web_Cache_Poisoning.md` |

### WSTG-IDNT — Identity Management

| ID | Test | File |
|---|---|---|
| WSTG-IDNT-01 | Role Definitions | `references/07-Identity_Management/01-Role_Definitions.md` |
| WSTG-IDNT-02 | User Registration Process | `references/07-Identity_Management/02-User_Registration_Process.md` |
| WSTG-IDNT-03 | Account Provisioning Process | `references/07-Identity_Management/03-Account_Provisioning_Process.md` |
| WSTG-IDNT-04 | Account Enumeration and Guessable User Account | `references/07-Identity_Management/04-Account_Enumeration_and_Guessable_User_Account.md` |
| WSTG-IDNT-05 | Email Address Verification | `references/07-Identity_Management/05-Email_Address_Verification.md` |

### WSTG-ATHN — Authentication

| ID | Test | File |
|---|---|---|
| WSTG-ATHN-01 | Default Credentials | `references/08-Authentication/01-Default_Credentials.md` |
| WSTG-ATHN-02 | Weak Lock Out Mechanism | `references/08-Authentication/02-Weak_Lock_Out_Mechanism.md` |
| WSTG-ATHN-03 | Bypassing Authentication Schema | `references/08-Authentication/03-Bypassing_Authentication_Schema.md` |
| WSTG-ATHN-04 | Vulnerable Remember Password | `references/08-Authentication/04-Vulnerable_Remember_Password.md` |
| WSTG-ATHN-05 | Browser Cache Weaknesses | `references/08-Authentication/05-Browser_Cache_Weaknesses.md` |
| WSTG-ATHN-06 | Weak Authentication Methods | `references/08-Authentication/06-Weak_Authentication_Methods.md` |
| WSTG-ATHN-07 | Weak Security Question Answer | `references/08-Authentication/07-Weak_Security_Question_Answer.md` |
| WSTG-ATHN-08 | Weak Password Change or Reset Functionalities | `references/08-Authentication/08-Weak_Password_Change_or_Reset_Functionalities.md` |
| WSTG-ATHN-09 | Weaker Authentication in Alternative Channel | `references/08-Authentication/09-Weaker_Authentication_in_Alternative_Channel.md` |
| WSTG-ATHN-10 | Multi-Factor Authentication (MFA) | `references/08-Authentication/10-Multi-Factor_Authentication.md` |
| WSTG-ATHN-11 | SAML Authentication | `references/08-Authentication/11-SAML_Authentication.md` |
| WSTG-ATHN-12 | Passkeys and WebAuthn | `references/08-Authentication/12-Passkeys_and_WebAuthn.md` |
| WSTG-ATHN-13 | OpenID Connect Relying Party | `references/08-Authentication/13-OpenID_Connect_Relying_Party.md` |

### WSTG-ATHZ — Authorization

| ID | Test | File |
|---|---|---|
| WSTG-ATHZ-01 | Directory Traversal and File Include | `references/09-Authorization/01-Directory_Traversal_File_Include.md` |
| WSTG-ATHZ-02 | Bypassing Authorization Schema | `references/09-Authorization/02-Bypassing_Authorization_Schema.md` |
| WSTG-ATHZ-03 | Privilege Escalation | `references/09-Authorization/03-Privilege_Escalation.md` |
| WSTG-ATHZ-04 | Insecure Direct Object References | `references/09-Authorization/04-Insecure_Direct_Object_References.md` |
| WSTG-ATHZ-05 | OAuth Weaknesses | `references/09-Authorization/05-OAuth_Weaknesses.md` |

### WSTG-SESS — Session Management

| ID | Test | File |
|---|---|---|
| WSTG-SESS-01 | Session Management Schema | `references/10-Session_Management/01-Session_Management_Schema.md` |
| WSTG-SESS-02 | Cookies Attributes | `references/10-Session_Management/02-Cookies_Attributes.md` |
| WSTG-SESS-03 | Session Fixation | `references/10-Session_Management/03-Session_Fixation.md` |
| WSTG-SESS-04 | Exposed Session Variables | `references/10-Session_Management/04-Exposed_Session_Variables.md` |
| WSTG-SESS-05 | Cross Site Request Forgery | `references/10-Session_Management/05-Cross_Site_Request_Forgery.md` |
| WSTG-SESS-06 | Logout Functionality | `references/10-Session_Management/06-Logout_Functionality.md` |
| WSTG-SESS-07 | Session Timeout | `references/10-Session_Management/07-Session_Timeout.md` |
| WSTG-SESS-08 | Session Puzzling | `references/10-Session_Management/08-Session_Puzzling.md` |
| WSTG-SESS-09 | Session Hijacking | `references/10-Session_Management/09-Session_Hijacking.md` |
| WSTG-SESS-10 | JSON Web Tokens | `references/10-Session_Management/10-JSON_Web_Tokens.md` |
| WSTG-SESS-11 | Concurrent Sessions | `references/10-Session_Management/11-Concurrent_Sessions.md` |

### WSTG-INJT — Injection

| ID | Test | File |
|---|---|---|
| WSTG-INJT-01 | Reflected Cross Site Scripting | `references/11-Injection/01-Reflected_Cross_Site_Scripting.md` |
| WSTG-INJT-02 | Stored Cross Site Scripting | `references/11-Injection/02-Stored_Cross_Site_Scripting.md` |
| WSTG-INJT-03 | HTTP Parameter Pollution | `references/11-Injection/03-HTTP_Parameter_Pollution.md` |
| WSTG-INJT-04 | SQL Injection | `references/11-Injection/04-SQL_Injection.md` |
| WSTG-INJT-05 | LDAP Injection | `references/11-Injection/05-LDAP_Injection.md` |
| WSTG-INJT-06 | XML Injection | `references/11-Injection/06-XML_Injection.md` |
| WSTG-INJT-07 | SSI Injection | `references/11-Injection/07-SSI_Injection.md` |
| WSTG-INJT-08 | XPath Injection | `references/11-Injection/08-XPath_Injection.md` |
| WSTG-INJT-09 | IMAP SMTP Injection | `references/11-Injection/09-IMAP_SMTP_Injection.md` |
| WSTG-INJT-10 | Code Injection | `references/11-Injection/10-Code_Injection.md` |
| WSTG-INJT-11 | Command Injection | `references/11-Injection/11-Command_Injection.md` |
| WSTG-INJT-12 | Format String Injection | `references/11-Injection/12-Format_String_Injection.md` |
| WSTG-INJT-13 | Incubated Vulnerability | `references/11-Injection/13-Incubated_Vulnerability.md` |
| WSTG-INJT-14 | HTTP Response Splitting | `references/11-Injection/14-HTTP_Response_Splitting.md` |
| WSTG-INJT-15 | HTTP Request Smuggling | `references/11-Injection/15-HTTP_Request_Smuggling.md` |
| WSTG-INJT-16 | Host Header Injection | `references/11-Injection/16-Host_Header_Injection.md` |
| WSTG-INJT-17 | Server-side Template Injection | `references/11-Injection/17-Server-side_Template_Injection.md` |
| WSTG-INJT-18 | Server-Side Request Forgery | `references/11-Injection/18-Server-Side_Request_Forgery.md` |
| WSTG-INJT-19 | Mass Assignment | `references/11-Injection/19-Mass_Assignment.md` |
| WSTG-INJT-20 | CSV Injection | `references/11-Injection/20-CSV_Injection.md` |
| WSTG-INJT-21 | Prototype Pollution | `references/11-Injection/21-Prototype_Pollution.md` |
| WSTG-INJT-22 | Insecure Deserialization | `references/11-Injection/22-Insecure_Deserialization.md` |
| WSTG-INJT-23 | Server-side URL Redirect | `references/11-Injection/23-Server-side_URL_Redirect.md` |
| WSTG-INJT-24 | Unicode Normalization and Case Mapping | `references/11-Injection/24-Unicode_Normalization_and_Case_Mapping.md` |
| WSTG-INJT-25 | JSON Parser Differentials | `references/11-Injection/25-JSON_Parser_Differentials.md` |
| WSTG-INJT-26 | Server-side Document Rendering Injection | `references/11-Injection/26-Server-side_Document_Rendering_Injection.md` |
| WSTG-INJT-27 | Regular Expression Denial of Service | `references/11-Injection/27-Regular_Expression_Denial_of_Service.md` |

### WSTG-ERRH — Error Handling

| ID | Test | File |
|---|---|---|
| WSTG-ERRH-01 | Improper Error Handling | `references/12-Error_Handling/01-Improper_Error_Handling.md` |

### WSTG-CRYP — Weak Cryptography

| ID | Test | File |
|---|---|---|
| WSTG-CRYP-01 | Weak Transport Layer Security | `references/13-Weak_Cryptography/01-Weak_Transport_Layer_Security.md` |
| WSTG-CRYP-02 | Padding Oracle | `references/13-Weak_Cryptography/02-Padding_Oracle.md` |
| WSTG-CRYP-03 | Sensitive Information Sent via Unencrypted Channels | `references/13-Weak_Cryptography/03-Sensitive_Information_Sent_via_Unencrypted_Channels.md` |
| WSTG-CRYP-04 | Weak Cryptographic Primitives | `references/13-Weak_Cryptography/04-Weak_Cryptographic_Primitives.md` |

### WSTG-BUSL — Business Logic

| ID | Test | File |
|---|---|---|
| WSTG-BUSL-01 | Business Logic Data Validation | `references/14-Business_Logic/01-Business_Logic_Data_Validation.md` |
| WSTG-BUSL-02 | Ability to Forge Requests | `references/14-Business_Logic/02-Ability_to_Forge_Requests.md` |
| WSTG-BUSL-03 | Integrity Checks | `references/14-Business_Logic/03-Integrity_Checks.md` |
| WSTG-BUSL-04 | Process Timing | `references/14-Business_Logic/04-Process_Timing.md` |
| WSTG-BUSL-05 | Number of Times a Function Can Be Used Limits | `references/14-Business_Logic/05-Number_of_Times_a_Function_Can_Be_Used_Limits.md` |
| WSTG-BUSL-06 | Circumvention of Work Flows | `references/14-Business_Logic/06-Circumvention_of_Work_Flows.md` |
| WSTG-BUSL-07 | Defenses Against Application Misuse | `references/14-Business_Logic/07-Defenses_Against_Application_Misuse.md` |
| WSTG-BUSL-08 | Upload of Unexpected File Types | `references/14-Business_Logic/08-Upload_of_Unexpected_File_Types.md` |
| WSTG-BUSL-09 | Upload of Malicious Files | `references/14-Business_Logic/09-Upload_of_Malicious_Files.md` |
| WSTG-BUSL-10 | Payment Functionality | `references/14-Business_Logic/10-Payment_Functionality.md` |
| WSTG-BUSL-11 | Denial of Inventory | `references/14-Business_Logic/11-Denial_of_Inventory.md` |

### WSTG-CLNT — Client-side

| ID | Test | File |
|---|---|---|
| WSTG-CLNT-01 | DOM-Based Cross Site Scripting | `references/15-Client-side/01-DOM-based_Cross_Site_Scripting.md` |
| WSTG-CLNT-02 | JavaScript Execution | `references/15-Client-side/02-JavaScript_Execution.md` |
| WSTG-CLNT-03 | HTML Injection | `references/15-Client-side/03-HTML_Injection.md` |
| WSTG-CLNT-04 | Client-side URL Redirect | `references/15-Client-side/04-Client-side_URL_Redirect.md` |
| WSTG-CLNT-05 | CSS Injection | `references/15-Client-side/05-CSS_Injection.md` |
| WSTG-CLNT-06 | Client-side Resource Manipulation | `references/15-Client-side/06-Client-side_Resource_Manipulation.md` |
| WSTG-CLNT-07 | Cross Origin Resource Sharing | `references/15-Client-side/07-Cross_Origin_Resource_Sharing.md` |
| WSTG-CLNT-08 | Clickjacking | `references/15-Client-side/08-Clickjacking.md` |
| WSTG-CLNT-09 | WebSockets | `references/15-Client-side/09-WebSockets.md` |
| WSTG-CLNT-10 | Web Messaging | `references/15-Client-side/10-Web_Messaging.md` |
| WSTG-CLNT-11 | Browser Storage | `references/15-Client-side/11-Browser_Storage.md` |
| WSTG-CLNT-12 | Cross Site Script Inclusion | `references/15-Client-side/12-Cross_Site_Script_Inclusion.md` |
| WSTG-CLNT-13 | Reverse Tabnabbing | `references/15-Client-side/13-Reverse_Tabnabbing.md` |
| WSTG-CLNT-14 | Client-side Template Injection | `references/15-Client-side/14-Client-Side_Template_Injection.md` |
| WSTG-CLNT-15 | DOM Clobbering | `references/15-Client-side/15-DOM_Clobbering.md` |
| WSTG-CLNT-16 | Cross-Site Leaks | `references/15-Client-side/16-Cross_Site_Leaks.md` |
| WSTG-CLNT-17 | Client-side Path Traversal | `references/15-Client-side/17-Client-side_Path_Traversal.md` |
| WSTG-CLNT-18 | Service Workers | `references/15-Client-side/18-Service_Workers.md` |
| WSTG-CLNT-19 | DNS Rebinding | `references/15-Client-side/19-DNS_Rebinding.md` |
| WSTG-CLNT-20 | Server-Sent Events | `references/15-Client-side/20-Server-Sent_Events.md` |

### WSTG-APIT — API Testing

| ID | Test | File |
|---|---|---|
| WSTG-APIT-01 | API Reconnaissance | `references/16-API_Testing/01-API_Reconnaissance.md` |
| WSTG-APIT-02 | API Broken Object Level Authorization | `references/16-API_Testing/02-API_Broken_Object_Level_Authorization.md` |
| WSTG-APIT-03 | Excessive Data Exposure | `references/16-API_Testing/03-Excessive_Data_Exposure.md` |
| WSTG-APIT-04 | API Broken Function Level Authorization | `references/16-API_Testing/04-API_Broken_Function_Level_Authorization.md` |
| WSTG-APIT-05 | Testing API Authentication Mechanisms | `references/16-API_Testing/05-Testing_API_Authentication_Mechanisms.md` |
| WSTG-APIT-06 | API Rate Limiting and Resource Consumption | `references/16-API_Testing/06-API_Rate_Limiting_and_Resource_Consumption.md` |
| WSTG-APIT-07 | API Mass Assignment | `references/16-API_Testing/07-API_Mass_Assignment.md` |
| WSTG-APIT-09 | Inbound Webhooks | `references/16-API_Testing/09-Inbound_Webhooks.md` |
| WSTG-APIT-10 | gRPC | `references/16-API_Testing/10-gRPC.md` |
| WSTG-APIT-99 | GraphQL | `references/16-API_Testing/99-GraphQL.md` |

### WSTG-WASM — WebAssembly Testing

| ID | Test | File |
|---|---|---|
| WSTG-WASM-01 | WebAssembly Reconnaissance | `references/17-WebAssembly_Testing/01-WebAssembly_Reconnaissance.md` |
| WSTG-WASM-02 | WebAssembly Static Analysis | `references/17-WebAssembly_Testing/02-WebAssembly_Static_Analysis.md` |
| WSTG-WASM-03 | WebAssembly Dynamic Analysis | `references/17-WebAssembly_Testing/03-WebAssembly_Dynamic_Analysis.md` |
| WSTG-WASM-04 | WebAssembly Memory Corruption | `references/17-WebAssembly_Testing/04-WebAssembly_Memory_Corruption.md` |
| WSTG-WASM-05 | WebAssembly Host Boundary and WASI Misconfigurations | `references/17-WebAssembly_Testing/05-WebAssembly_Host_Boundary_and_WASI_Misconfigurations.md` |
| WSTG-WASM-06 | WebAssembly Resource Exhaustion and Concurrency | `references/17-WebAssembly_Testing/06-WebAssembly_Resource_Exhaustion_and_Concurrency.md` |

<!-- END GENERATED TEST INDEX -->

---

Content © OWASP Foundation and WSTG contributors, licensed CC BY-SA 4.0 (https://github.com/OWASP/wstg). This skill is a community packaging and is not an official OWASP project.
