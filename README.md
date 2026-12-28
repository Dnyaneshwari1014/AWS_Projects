# AWS Three-Tier Web Application (Conceptual)

## Goal
Demonstrate a common three-tier design separating presentation, application, and data layers.

## Architecture
```mermaid
flowchart TD
  U[Users] --> W[Web / Presentation Tier]
  W --> A[Application Tier]
  A --> D[(Relational Database)]
  subgraph VPC
    W
    A
    D
  end
```

## AWS services represented
- Amazon VPC and public/private subnet concepts
- EC2 compute tier
- Security groups and network boundaries
- Amazon RDS database tier

## Repository contents
- `architecture/`: Mermaid architecture diagram
- `terraform/`: illustrative Terraform starter configuration
- `docs/`: design notes and validation checklist

## Validation
Review the Terraform configuration, run `terraform fmt -check`, then `terraform init` and `terraform validate` in an appropriately configured Terraform environment. These steps do not deploy resources. Do not apply the configuration without a separate security, networking, and cost review.

## Status
Conceptual demonstration; not deployed to AWS.
