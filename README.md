# 🔗 Serverless URL Shortener

A serverless URL shortener built using **AWS Lambda, Amazon API Gateway, and Amazon DynamoDB**. The application generates a unique short code for a long URL and redirects users to the original URL through an HTTP 301 redirect.

## 🚀 Live API

**API Base URL:**

`https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage`

### Example Short URL

`https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/dfbnk5`

The above short URL redirects to the original URL stored in DynamoDB.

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

## 🔄 Request Flow

### URL Creation

```text
Client
  ↓
POST /shorten
  ↓
API Gateway
  ↓
Lambda
  ↓
Generate short code
  ↓
DynamoDB
  ↓
Return short URL
```

### URL Redirection

```text
Browser
  ↓
GET /{short_code}
  ↓
API Gateway
  ↓
Lambda
  ↓
DynamoDB lookup
  ↓
Original URL
  ↓
HTTP 301 Redirect
  ↓
Destination website
```

---

# 🛠️ Technologies Used

| Technology             | Purpose                              |
| ---------------------- | ------------------------------------ |
| **AWS Lambda**         | Serverless backend logic             |
| **Amazon API Gateway** | HTTP API endpoints                   |
| **Amazon DynamoDB**    | Stores short codes and original URLs |
| **Amazon CloudWatch**  | Lambda execution logs and monitoring |
| **AWS SAM**            | Infrastructure/deployment framework  |
| **Python**             | Lambda backend implementation        |
| **Git**                | Version control                      |
| **GitHub**             | Source code hosting                  |
| **PowerShell / cURL**  | API testing                          |

---

# 📌 API Documentation

## 1. Create Short URL

### Endpoint

```http
POST /shorten
```

### Full URL

```text
https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/shorten
```

### Headers

```http
Content-Type: application/json
```

### Request Body

```json
{
  "url": "https://www.google.com"
}
```

### Example PowerShell Request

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

### Expected Response

```text
HTTP/1.1 301 Moved Permanently
Location: https://www.google.com
```

The browser/client follows the `Location` header and opens the original URL.

---

# 🗄️ DynamoDB Data

The application stores the relationship between a generated short code and the original URL.

Example record:

```json
{
  "short_code": "dfbnk5",
  "url": "https://www.google.com"
}
```

The record was verified in the DynamoDB table during testing.

---

# 📊 Monitoring

AWS Lambda automatically sends execution information to **Amazon CloudWatch Logs**.

CloudWatch can be used to monitor:

* Lambda invocations
* Execution duration
* Errors
* Request IDs
* Application logs
* Function performance

Example verified invocation:

```text
Duration: approximately 92 ms
Status: Lambda invocation recorded successfully
```

---

# 🚀 Deployment

This project uses **AWS SAM (Serverless Application Model)** for deployment.

## Prerequisites

Install/configure:

* AWS Account
* AWS CLI
* AWS SAM CLI
* Python
* Git
* GitHub account

Verify AWS CLI:

```bash
aws --version
```

Verify SAM:

```bash
sam --version
```

Verify AWS authentication:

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

This builds the Lambda application based on `template.yaml`.

---

# 🚀 Deploy the Application

For the first deployment:

```bash
sam deploy --guided
```

During guided deployment, SAM will ask for configuration such as:

* AWS Region
* Stack name
* Confirmation of changes
* IAM role creation
* Save deployment configuration

After successful deployment, SAM will provide the API endpoint.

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

Example:

```json
{
  "short_code": "abc123",
  "short_url": "https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/abc123"
}
```

## Test Redirect

```powershell
curl.exe -i "https://74xjfdgza9.execute-api.us-east-1.amazonaws.com/Stage/abc123"
```

Expected:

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

### Important Files

**`template.yaml`**

Defines the AWS serverless infrastructure and resources.

**`src/`**

Contains the backend Lambda application code.

**`frontend/`**

Contains the frontend portion of the application, if enabled in the deployment.

---

# 🔐 Security Considerations

For a production-ready implementation, consider adding:

* URL validation
* Rate limiting
* AWS WAF
* Authentication where required
* Input sanitization
* DynamoDB encryption
* Least-privilege IAM policies
* CloudWatch alarms
* Custom domain
* HTTPS enforcement
* Abuse/malicious URL protection

---

# 💡 Future Improvements

Possible improvements include:

* Custom aliases instead of random short codes
* URL expiration
* Click analytics
* QR code generation
* Custom domain
* Frontend dashboard
* Authentication
* Rate limiting
* URL validation
* CloudWatch alarms
* AWS WAF integration
* Infrastructure as Code improvements
* CI/CD using GitHub Actions

---

# 👨‍💻 Author

**Suraj Pandey**

GitHub:

https://github.com/surajpandey1999

Repository:

https://github.com/surajpandey1999/serverless-url-shortener

---

# 📄 License

This project is intended for educational and portfolio purposes.
