# Design notes

- Separate web, application, and data responsibilities.
- Place database resources in private subnets in a real deployment.
- Restrict security-group ingress to required sources and ports.
- Use managed secrets, encryption at rest/in transit, backups, and monitoring.
- Add multi-AZ design and scaling only after requirements and budget are defined.
