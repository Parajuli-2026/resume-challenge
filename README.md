# ☁️ AWS Cloud Resume Challenge

A serverless, cloud-native resume website built on AWS using Infrastructure as Code (Terraform) and automated CI/CD pipelines (GitHub Actions).

🔗 **Live Website:** [biggestcloud.online](https://biggestcloud.online)

---

## 🏗️ Architecture

```text
User ──▶ NameCheap / DNS ──▶ CloudFront (HTTPS) ──▶ S3 (Static Frontend)
                                │
                                ▼ (JS Fetch API)
                           API Gateway ──▶ AWS Lambda (Python) ──▶ DynamoDB (Visitor Count)
```

### How It Works
* **Frontend:** Static HTML, CSS, and JavaScript hosted in a private **Amazon S3** bucket and served globally via **Amazon CloudFront** with an **ACM** SSL/TLS certificate.
* **Visitor Counter API:** JavaScript on the frontend calls an **Amazon API Gateway** endpoint, triggering an **AWS Lambda** function (Python) that atomically updates and retrieves the visitor count from **Amazon DynamoDB**.
* **Infrastructure as Code:** All AWS resources, IAM roles, and OIDC trust policies are provisioned and managed using **Terraform** with remote state stored in S3.
* **CI/CD Automation:** **GitHub Actions** authenticates securely to AWS via **OIDC** (zero hardcoded credentials), runs Python unit tests, deploys Terraform infrastructure changes, syncs frontend files to S3, and invalidates the CloudFront cache.

---

## 🛠️ Tech Stack

* **Cloud Provider:** AWS (S3, CloudFront, ACM, API Gateway, Lambda, DynamoDB, IAM)
* **Infrastructure as Code:** Terraform (Remote S3 Backend)
* **Backend & Testing:** Python 3, `boto3`, `pytest` / `unittest`
* **Frontend:** HTML5, CSS3, Vanilla JavaScript
* **CI/CD & Version Control:** Git, GitHub Actions (with OpenID Connect)

---

## 📁 Repository Structure

```text
resume-challenge/
├── .github/
│   └── workflows/           # GitHub Actions CI/CD pipelines (frontend, backend, terraform)
├── backend/                 # Python Lambda function code & unit tests
├── frontend/                # HTML, CSS, and JS files for the resume site
├── terraform/               # Terraform configuration files (providers, S3, CloudFront, API, DynamoDB)
├── .gitignore
└── README.md
```

---

## 🚀 Deployment & CI/CD Workflow

1. **Pull Requests / Feature Branches:** Triggers automated `pytest` unit tests for the Lambda function and runs `terraform plan` to preview infrastructure changes.
2. **Push to `main`:**
   * **Backend Workflow:** Packages the Python Lambda code, runs unit tests, and updates the AWS Lambda function.
   * **Frontend Workflow:** Syncs updated static assets to the S3 bucket and creates a CloudFront cache invalidation.
   * **Infrastructure Workflow:** Applies validated Terraform changes automatically.

---

## 💡 Key Challenges & Lessons Learned

* **Keyless CI/CD Security:** Configured GitHub OIDC federation with an AWS IAM role scoped to least-privilege permissions instead of storing long-lived AWS access keys in GitHub Secrets.
* **Cross-Region Certificate Management:** Provisioned the ACM certificate in `us-east-1` as required by CloudFront while managing DNS validation records cleanly.
* **Automated Testing:** Mocked DynamoDB interactions using `moto` / `unittest.mock` to validate visitor counter logic before every deployment.
