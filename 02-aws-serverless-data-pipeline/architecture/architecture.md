
# AWS Serverless Data Pipeline Architecture

## Architecture Diagram

```mermaid
flowchart TD
    A[CSV File] --> B[Amazon S3]
    B --> C[S3 Event Notification]
    C --> D[AWS Lambda]
    D --> E[Amazon SQS]
    E --> F[Processing Lambda]
    F --> G[Amazon DynamoDB]
    H[Amazon CloudWatch] -. Monitoring .-> D
    H -. Monitoring .-> F
```

## Architecture Explanation

- CSV files are uploaded to Amazon S3.
- S3 generates an event notification.
- AWS Lambda handles the incoming event.
- Amazon SQS provides message queuing.
- Processing Lambda performs data processing.
- DynamoDB stores the processed results.
- CloudWatch monitors Lambda execution and errors.

## Key Benefits

- Event-driven processing
- Serverless architecture
- Scalable message handling
- Reduced infrastructure management
- Centralized monitoring

## Note

This is a proposed architecture. The complete SQS integration and second Lambda are conceptual extensions and have not been deployed or validated.
