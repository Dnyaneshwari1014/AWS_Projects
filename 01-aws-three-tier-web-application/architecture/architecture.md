
# AWS Three-Tier Web Application Architecture

## Architecture Diagram

```mermaid
flowchart TB
    U[Internet Users] --> IGW[Internet Gateway]
    IGW --> ALB[Application Load Balancer]

    subgraph VPC[AWS VPC]
        subgraph PUB[Public Subnets]
            ALB
        end

        subgraph PRIV[Private Application Subnets]
            EC2A[EC2 App Server AZ A]
            EC2B[EC2 App Server AZ B]
        end

        subgraph DB[Private Database Subnets]
            RDS[(Amazon RDS)]
        end

        ALB --> EC2A
        ALB --> EC2B
        EC2A --> RDS
        EC2B --> RDS
    end
```

## Architecture Explanation

- Users access the application through the Internet Gateway.
- Application Load Balancer distributes incoming traffic.
- EC2 instances host the application in private subnets.
- Amazon RDS stores application data in private database subnets.
- Security Groups control communication between layers.

## Key Benefits

- Network isolation
- High availability across Availability Zones
- Scalable application infrastructure
- Secure database access
