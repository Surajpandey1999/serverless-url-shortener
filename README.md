# 🔗 Serverless URL Shortener

A production-style **serverless URL shortening application** built using **AWS Lambda, Amazon API Gateway, Amazon DynamoDB, Amazon CloudWatch, AWS SAM, and Python**.

The application accepts a long URL, generates a unique short code, stores the URL mapping in DynamoDB, and redirects users to the original URL using an HTTP **301 Moved Permanently** response.

---

## 🚀 Live API

### API Base URL

```text
https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage
```

### Create Short URL

```text
POST /shorten
```

### Redirect Endpoint

```text
GET /{short_code}
```

### Verified Example

Short code:

```text
dfbnk5
```

Short URL:

```text
https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/dfbnk5
```

The endpoint was successfully tested with an HTTP 301 redirect to:

```text
https://www.google.com
```

---

# 🏗️ Architecture

```mermaid
flowchart TD
    U[User / Client] -->|POST /shorten| API[Amazon API Gateway]
    API --> L[AWS Lambda]
    L -->|Generate short code| DB[Amazon DynamoDB]
    DB -->|Store URL mapping| L
    L -->|JSON response| API
    API --> U

    B[Browser] -->|GET /short_code| API2[Amazon API Gateway]
    API2 --> L2[AWS Lambda]
    L2 -->|Lookup short code| DB2[Amazon DynamoDB]
    DB2 -->|Return original URL| L2
    L2 -->|HTTP 301 Redirect| API2
    API2 --> B

    L --> CW[Amazon CloudWatch]
    L2 --> CW
```

---

# 🔄 Application Flow

## 1. URL Shortening Flow

```text
Client
   ↓
POST /shorten
   ↓
Amazon API Gateway
   ↓
AWS Lambda
   ↓
Generate unique short code
   ↓
Amazon DynamoDB
   ↓
Store short_code + original URL
   ↓
Return JSON response
   ↓
Client
```

## 2. URL Redirection Flow

```text
Browser
   ↓
GET /{short_code}
   ↓
Amazon API Gateway
   ↓
AWS Lambda
   ↓
DynamoDB lookup
   ↓
Retrieve original URL
   ↓
HTTP 301 Redirect
   ↓
Destination Website
```

---

# 🛠️ Technologies Used

| Technology             | Purpose                                                |
| ---------------------- | ------------------------------------------------------ |
| **AWS Lambda**         | Executes serverless backend logic                      |
| **Amazon API Gateway** | Provides HTTP API endpoints                            |
| **Amazon DynamoDB**    | Stores short codes and original URLs                   |
| **Amazon CloudWatch**  | Monitoring, logs, request tracking and troubleshooting |
| **AWS SAM**            | Infrastructure-as-Code and serverless deployment       |
| **Python**             | Backend Lambda implementation                          |
| **Git**                | Version control                                        |
| **GitHub**             | Source code hosting                                    |
| **PowerShell / cURL**  | API testing                                            |

---

# 📌 API Documentation

## 1. Create Short URL

### Endpoint

```text
POST /shorten
```

### Full Endpoint

```text
https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/shorten
```

### Request Headers

```text
Content-Type: application/json
```

### Request Body

```json
{
  "url": "https://www.google.com"
}
```

### PowerShell Request

```powershell
$body = @{
    url = "https://www.google.com"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/shorten" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

### Example Response

```json
{
  "short_code": "dfbnk5",
  "short_url": "https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/dfbnk5"
}
```

---

# 2. Redirect to Original URL

### Endpoint

```text
GET /{short_code}
```

### Example

```text
GET /dfbnk5
```

### Full URL

```text
https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/dfbnk5
```

### cURL Test

```powershell
curl.exe -i "https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/dfbnk5"
```

### Verified Response

```text
HTTP/1.1 301 Moved Permanently
Location: https://www.google.com
```

The browser or HTTP client follows the `Location` header and opens the original destination.

---

# 🗄️ DynamoDB Data Model

The application stores the relationship between the generated short code and the original URL.

### Example Record

```json
{
  "short_code": "dfbnk5",
  "url": "https://www.google.com"
}
```

### Data Flow

```text
short_code
    ↓
DynamoDB lookup
    ↓
original URL
    ↓
HTTP 301 redirect
```

The `dfbnk5` record was successfully verified in DynamoDB during testing.

---

# 📊 Monitoring with Amazon CloudWatch

AWS Lambda automatically sends execution information to Amazon CloudWatch Logs.

CloudWatch can be used to monitor:

* Lambda invocations
* Execution duration
* Request IDs
* Application logs
* Errors
* Function performance
* Troubleshooting information

### Verified Lambda Invocation

```text
Request ID:
152e1bc0-3177-4ddc-af08-74157f9332da

Duration:
Approximately 92 ms

Status:
Invocation recorded successfully
```

---

# 🧪 Testing

## Test 1 — Create Short URL

```powershell
$body = @{
    url = "https://www.youtube.com"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/shorten" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

### Example Response

```json
{
  "short_code": "abc123",
  "short_url": "https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/abc123"
}
```

---

## Test 2 — Redirect

Replace `abc123` with the generated short code.

```powershell
curl.exe -i "https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/abc123"
```

### Expected Response

```text
HTTP/1.1 301 Moved Permanently
Location: https://www.youtube.com
```

---

# ✅ Verified Project Tests

The following components and flows have been tested:

* ✅ API Gateway POST endpoint
* ✅ Lambda invocation
* ✅ Short-code generation
* ✅ DynamoDB write
* ✅ DynamoDB record verification
* ✅ API Gateway GET endpoint
* ✅ DynamoDB lookup
* ✅ HTTP 301 redirect
* ✅ CloudWatch Lambda logs
* ✅ End-to-end URL shortening flow

---

# 🚀 Deployment

This project uses **AWS SAM (Serverless Application Model)** for infrastructure management and deployment.

## Prerequisites

Install and configure:

* AWS Account
* AWS CLI
* AWS SAM CLI
* Python
* Git
* GitHub account

---

## Verify AWS CLI

```powershell
aws --version
```

## Verify AWS SAM

```powershell
sam --version
```

## Verify AWS Authentication

```powershell
aws sts get-caller-identity
```

---

# 📦 Clone the Repository

```powershell
git clone https://github.com/surajpandey1999/serverless-url-shortener.git
```

Enter the project directory:

```powershell
cd serverless-url-shortener
```

---

# 🔨 Build the Application

Run:

```powershell
sam build
```

AWS SAM uses `template.yaml` to build the serverless application and prepare the Lambda deployment package.

---

# 🚀 Deploy the Application

For the first deployment:

```powershell
sam deploy --guided
```

During guided deployment, SAM may ask for:

* Stack name
* AWS Region
* Confirmation of changes
* IAM role creation
* Deployment configuration
* Saving configuration for future deployments

After successful deployment, SAM provides the API Gateway endpoint.

Example:

```text
https://xxxxxxxxxx.execute-api.us-east-1.amazonaws.com/Stage
```

---

# 📁 Project Structure

```text
serverless-url-shortener/
│
├── template.yaml
├── README.md
├── LICENSE
├── .gitignore
│
├── src/
│   └── Lambda backend source code
│
└── frontend/
    └── Frontend application files
```

---

# 📄 Important Files

## `template.yaml`

Defines the AWS serverless infrastructure and resources used by the application.

It is used by AWS SAM to provision and deploy the required cloud resources.

## `src/`

Contains the Python backend Lambda implementation.

## `frontend/`

Contains frontend application files used by the project.

## `README.md`

Contains project documentation, architecture, API documentation, deployment instructions and testing examples.

---

# 🔐 Security Considerations

The current project is designed primarily for educational and portfolio purposes.

For production deployment, additional security controls should be considered:

* URL validation
* Input sanitization
* Rate limiting
* AWS WAF
* Least-privilege IAM policies
* DynamoDB encryption
* CloudWatch alarms
* Malicious URL protection
* Abuse prevention
* Authentication where required
* Custom domain
* HTTPS enforcement
* API throttling

---

# 💡 Future Improvements

Potential improvements include:

* Custom URL aliases
* URL expiration
* Click analytics
* QR code generation
* Custom domain
* Frontend dashboard
* User authentication
* Advanced URL validation
* Rate limiting
* CloudWatch alarms
* AWS WAF integration
* GitHub Actions CI/CD
* Automated testing
* Infrastructure-as-Code improvements
* Custom analytics dashboard

---

# 📈 Future Architecture

The application can be extended into a more complete production architecture:

```text
                    ┌──────────────────┐
                    │      Users       │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │   API Gateway    │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │   AWS Lambda     │
                    └───────┬──────────┘
                            │
                 ┌──────────┴──────────┐
                 ▼                     ▼
        ┌─────────────────┐    ┌─────────────────┐
        │   DynamoDB      │    │   CloudWatch    │
        │ URL Mappings    │    │ Logs & Alarms   │
        └─────────────────┘    └─────────────────┘

                    Future additions
                            │
             ┌──────────────┼──────────────┐
             ▼              ▼              ▼
        ┌─────────┐    ┌──────────┐   ┌──────────┐
        │   WAF   │    │ Custom   │   │ GitHub   │
        │         │    │ Domain   │   │ Actions  │
        └─────────┘    └──────────┘   └──────────┘
```

---

# 🎯 Key Learning Outcomes

Through this project, the following AWS and DevOps concepts were implemented:

* Serverless architecture
* AWS Lambda
* API Gateway
* DynamoDB
* CloudWatch monitoring
* AWS SAM
* Infrastructure-as-Code concepts
* REST API development
* HTTP status codes
* HTTP 301 redirects
* NoSQL data storage
* AWS resource integration
* API testing
* Git and GitHub
* Cloud deployment
* Application monitoring

---

# 👨‍💻 Author

## Suraj Pandey

GitHub:

https://github.com/surajpandey1999

Repository:

https://github.com/surajpandey1999/serverless-url-shortener

---

# 📄 License

This project is intended for **educational and portfolio purposes** and is distributed under the MIT License.
