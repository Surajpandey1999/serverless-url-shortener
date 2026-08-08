# 🔗 Serverless URL Shortener

A serverless URL shortener built using **AWS Lambda, Amazon API Gateway, Amazon DynamoDB, and Amazon CloudWatch**.

The application accepts a long URL, generates a unique short code, stores the mapping in DynamoDB, and redirects users to the original URL using an HTTP **301 Moved Permanently** response.

---

## 🚀 Live API

### API Base URL

```text
https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage
```

### Example Short URL

```text
https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/dfbnk5
```

The short URL was successfully tested and redirects to:

```text
https://www.google.com
```

---

# 🏗️ Architecture

```mermaid
flowchart TD
    A[User / Client] -->|POST /shorten| B[Amazon API Gateway]
    B --> C[AWS Lambda]

    C -->|Generate short code| D[Amazon DynamoDB]
    D -->|Store short code + original URL| C

    C -->|JSON Response| B
    B --> A

    A2[User / Browser] -->|GET /short_code| B2[Amazon API Gateway]
    B2 --> C2[AWS Lambda]
    C2 -->|Lookup short code| D2[Amazon DynamoDB]
    D2 -->|Original URL| C2
    C2 -->|HTTP 301 Redirect| B2
    B2 --> A2
```

---

# 🔄 Request Flow

## URL Creation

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
Return short URL
  ↓
Client
```

## URL Redirection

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

| Technology             | Purpose                                 |
| ---------------------- | --------------------------------------- |
| **AWS Lambda**         | Serverless backend logic                |
| **Amazon API Gateway** | HTTP API endpoints                      |
| **Amazon DynamoDB**    | Stores short codes and original URLs    |
| **Amazon CloudWatch**  | Lambda execution logs and monitoring    |
| **AWS SAM**            | Infrastructure and deployment framework |
| **Python**             | Lambda backend implementation           |
| **Git**                | Version control                         |
| **GitHub**             | Source code hosting                     |
| **PowerShell / cURL**  | API testing                             |

---

# 📌 API Documentation

## 1. Create Short URL

### Endpoint

```http
POST /shorten
```

### Full Endpoint

```text
https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/shorten
```

### Request Headers

```http
Content-Type: application/json
```

### Request Body

```json
{
  "url": "https://www.google.com"
}
```

### PowerShell Example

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

```http
GET /{short_code}
```

### Example

```http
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

The browser/client follows the `Location` header and opens the original URL.

---

# 🗄️ DynamoDB

The application stores the relationship between the generated short code and the original URL.

### Example DynamoDB Record

```json
{
  "short_code": "dfbnk5",
  "url": "https://www.google.com"
}
```

The `dfbnk5` record was successfully verified in the DynamoDB table during testing.

---

# 📊 Monitoring with CloudWatch

AWS Lambda automatically sends execution information to **Amazon CloudWatch Logs**.

CloudWatch can be used to monitor:

* Lambda invocations
* Execution duration
* Request IDs
* Application logs
* Errors
* Function performance

### Verified Lambda Invocation

```text
RequestId: 152e1bc0-3177-4ddc-af08-74157f9332da
Duration: approximately 92 ms
Status: Invocation recorded successfully
```

---

# 🚀 Deployment

This project uses **AWS SAM (Serverless Application Model)** for infrastructure and deployment.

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

```bash
aws --version
```

## Verify AWS SAM

```bash
sam --version
```

## Verify AWS Authentication

```bash
aws sts get-caller-identity
```

---

# 📦 Clone the Repository

```bash
git clone https://github.com/surajpandey1999/serverless-url-shortener.git
```

Enter the project directory:

```bash
cd serverless-url-shortener
```

---

# 🔨 Build the Application

Run:

```bash
sam build
```

This builds the serverless application using the infrastructure defined in `template.yaml`.

---

# 🚀 Deploy the Application

For the first deployment, run:

```bash
sam deploy --guided
```

During guided deployment, AWS SAM may ask for:

* Stack name
* AWS Region
* Confirmation of changes
* IAM role creation
* Deployment configuration

After successful deployment, SAM provides the API Gateway endpoint.

Example:

```text
https://xxxxxxxxxx.execute-api.us-east-1.amazonaws.com/Stage
```

---

# 🧪 Testing

## Test URL Creation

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

## Test Redirect

Replace `abc123` with the generated short code:

```powershell
curl.exe -i "https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/abc123"
```

### Expected Response

```text
HTTP/1.1 301 Moved Permanently
Location: https://www.youtube.com
```

---

# 🔍 Verified Project Tests

The following functionality has been successfully tested:

* [x] API Gateway POST endpoint
* [x] Lambda invocation
* [x] Short-code generation
* [x] DynamoDB write
* [x] DynamoDB record verification
* [x] API Gateway GET endpoint
* [x] DynamoDB lookup
* [x] HTTP 301 redirect
* [x] CloudWatch Lambda logs
* [x] End-to-end URL shortening flow

---

# 📁 Project Structure

```text
serverless-url-shortener/
│
├── template.yaml
├── README.md
│
├── src/
│   └── ...
│
├── frontend/
│   └── ...
│
└── ...
```

## Important Files

### `template.yaml`

Defines the AWS serverless infrastructure and resources.

### `src/`

Contains the backend Lambda application code.

### `frontend/`

Contains the frontend application files, if enabled and deployed as part of the project.

---

# 🔐 Security Considerations

For production use, the following improvements are recommended:

* URL validation
* Input sanitization
* Rate limiting
* AWS WAF
* Least-privilege IAM policies
* DynamoDB encryption
* CloudWatch alarms
* Abuse and malicious URL protection
* Custom domain
* HTTPS enforcement
* Authentication where required

---

# 💡 Future Improvements

Possible future enhancements include:

* Custom URL aliases
* URL expiration
* Click analytics
* QR code generation
* Custom domain
* Frontend dashboard
* User authentication
* Rate limiting
* Advanced URL validation
* CloudWatch alarms
* AWS WAF integration
* CI/CD using GitHub Actions
* Infrastructure-as-Code improvements

---

# 👨‍💻 Author

**Suraj Pandey**

### GitHub

```text
https://github.com/surajpandey1999
```

### Repository

```text
https://github.com/surajpandey1999/serverless-url-shortener
```

---

# 📄 License

This project is intended for educational and portfolio purposes.
