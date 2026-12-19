# AWS Three-Tier Web Application

## Project Overview

This project demonstrates the design and deployment of a highly available, scalable, and secure three-tier web application on Amazon Web Services (AWS).

The infrastructure is deployed inside a custom Amazon VPC across two Availability Zones. Public and private subnets are configured to provide network isolation, while an Application Load Balancer distributes incoming application traffic.

The Flask application is containerized using Docker and deployed on EC2 instances. An Auto Scaling Group manages application instance capacity to support scalability and availability.

## Architecture Diagram

![AWS Three-Tier Architecture](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/architecture/three-tier-architecture.png)

## AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon VPC | Isolated network environment |
| Public Subnets | Host internet-facing resources |
| Private Subnets | Host application and database resources |
| Internet Gateway | Provides internet connectivity to public resources |
| NAT Gateway | Enables outbound internet access from private subnets |
| Route Tables | Control network traffic routing |
| Security Groups | Control inbound and outbound traffic |
| Amazon EC2 | Hosts the application |
| Application Load Balancer | Distributes incoming application traffic |
| EC2 Auto Scaling | Automatically adjusts application instance capacity |
| Amazon RDS | Managed relational database service |
| AWS IAM | Manages access permissions |
| AWS Systems Manager | Enables secure instance management |

## Network Architecture

- Created a custom VPC with an appropriate CIDR range.
- Configured two Availability Zones for improved availability.
- Created two public subnets.
- Created two private application subnets.
- Created two private database subnets.
- Attached an Internet Gateway to the VPC.
- Configured a NAT Gateway for outbound internet connectivity from private subnets.
- Created separate route tables for public and private subnet traffic.
- Configured dedicated Security Groups to control communication between application components.

## Application Deployment

- Developed a web application using Python Flask.
- Created a Dockerfile to containerize the application.
- Built and tested the Docker image.
- Pushed the application image to Docker Hub.
- Deployed the containerized application on Amazon EC2 instances.
- Configured the application to listen on port 5000.

## Load Balancing and Auto Scaling

- Configured an Application Load Balancer to distribute incoming traffic.
- Created a Target Group for application EC2 instances.
- Configured health checks to monitor application availability.
- Configured an EC2 Auto Scaling Group across two Availability Zones.
- Configured scaling policies to adjust application capacity based on demand.

## Security Configuration

- Used separate Security Groups for different infrastructure components.
- Restricted application access to authorized traffic sources.
- Restricted database connectivity to the application security group.
- Used IAM roles for AWS service permissions.
- Used AWS Systems Manager for secure EC2 management.
- Deployed application instances in private subnets.


## AWS Infrastructure Screenshots

### 1. VPC and subnet configuration.


  ![VPC](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/01.vpc-created.png)
  
  ![subnet](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/02.subnets-created.png)
  

### 2. Route Table Configuration


![Public Route Table Configuration](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/4.Route-tables/01.public-route-table.png)

![Privat-app Route Table Configuration](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/4.Route-tables/02-private-app-route-table.png)

![Private-db Route Table Configuration](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/4.Route-tables/03-private-db-route-table.png)

### 3. NAT Gateway and Internet Gateway


![NAT Gateway](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/05.nat-gateway.png)

![Internet Gateway](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/03.internet-gateway.png)


### 4. Security Group Configuration


![APP-Security Group Configuration](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/6.Security-groups/1.app-security-group.png)

![ALB-Security Group Configuration](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/6.Security-groups/2.alb-security-group.png)

![RDS-Security Group Configuration](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/6.Security-groups/3.rds-security-group.png)


### 5. EC2 Instances


![EC2 Instances](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/11.Running-ec2-instances.png)


### 6. Application Load Balancer


![Application Load Balancer](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/8.application-loadBL.png)


### 7. Auto Scaling Group


![Auto Scaling Group](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/10.auto-scaling-group.png)


### 8. Successful Application Access


![Application Running Successfully](https://github.com/vasanthahrkit79/aws-cloud-projects/blob/main/aws-three-tier-application/screenshots/14.application-output.png)  


## Project Folder Structure

```text
aws-three-tier-application/
│
├── application/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── architecture/
│   └── aws-three-tier-architecture.png
│
├── screenshots/
│
├── .dockerignore
├── .gitignore
└── README.md
```

## Testing and Validation

- Verified public application access through the Application Load Balancer.
- Validated application availability through Target Group health checks.
- Tested application container deployment.
- Verified EC2 instance connectivity and network communication.
- Tested Auto Scaling functionality.
- Verified communication between application and backend infrastructure.

## Challenges and Troubleshooting

During implementation, I worked on troubleshooting:

- VPC routing and subnet connectivity.
- Internet access from private subnets.
- Security Group communication.
- Docker image building and container deployment.
- Application connectivity.
- Load Balancer target health checks.
- EC2 Auto Scaling configuration.

## Key Learnings

Through this project, I gained practical experience in:

- AWS VPC and network architecture.
- Public and private subnet configuration.
- AWS routing and network security.
- EC2 deployment and management.
- Docker containerization.
- Application Load Balancing.
- EC2 Auto Scaling.
- IAM roles and Systems Manager.
- AWS infrastructure troubleshooting.

## Author

**Vasanthakumara H R**

Cloud & DevOps Engineer | AWS | Docker | Kubernetes | Jenkins | Terraform

GitHub: [vasanthahrkit79](https://github.com/vasanthahrkit79)

