
# AWS Security & Cost Governance Architecture

## Architecture Diagram

```mermaid id="p3sec"
flowchart TD
    A[AWS Account] --> B[IAM Access Control]
    B --> C[Amazon S3]
    D[AWS KMS] --> C
    A --> E[AWS CloudTrail]
    E --> F[Amazon CloudWatch]
    A --> G[AWS Cost Explorer]
    G --> H[AWS Budgets and Alerts]
    F --> I[Security Monitoring]
    I --> J[Audit and Review]
```

## Architecture Explanation

- IAM manages user permissions and access.
- S3 stores data with public access blocked.
- KMS represents encryption key management.
- CloudTrail records account activity.
- CloudWatch supports monitoring and alerting.
- Cost Explorer helps analyze AWS spending.
- AWS Budgets supports cost alerts.

## Key Benefits

- Improved access security
- Data protection
- Centralized activity monitoring
- Cost visibility
- Better cloud governance

## Note

This is a conceptual architecture. The services and integrations have not been deployed or validated in a live AWS account.
