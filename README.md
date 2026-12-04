# ☁️ AWS Infrastructure as Code Starter

> **ES:** Plantilla reproducible de **Infrastructure as Code (IaC)** con **Terraform** para aprovisionar una base segura en **AWS** (VPC con subredes pública/privada, Data Lake en S3 cifrado, repositorio ECR e IAM de mínimo privilegio) junto a un microservicio contenedorizado listo para despliegue.  
> **EN:** Reproducible **Infrastructure as Code (IaC)** starter with **Terraform** to provision a secure **AWS** foundation (VPC with public/private subnets, encrypted S3 Data Lake, ECR repository, and least-privilege IAM role) paired with a containerized microservice ready for deployment.

![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-7B42BC?style=for-the-badge&logo=terraform&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)

---

## 🏗️ Arquitectura AWS / AWS Architecture

```mermaid
flowchart TD
    GHA["GitHub Actions CI\n(terraform fmt + validate)"] --> TF["Terraform IaC"]
    TF --> VPC["AWS VPC (10.0.0.0/16)"]
    VPC --> PUB["Public Subnet + IGW"]
    VPC --> PRIV["Private Subnet"]
    TF --> S3["Amazon S3 Data Lake\n(SSE-S3 + Versioning + Block Public)"]
    TF --> ECR["Amazon ECR\n(Container Registry)"]
    TF --> IAM["IAM Role\n(Least-Privilege S3 Access)"]
    ECR --> APP["Containerized Service (app.py)"]
    IAM --> APP
    APP --> S3
```

## 🔐 Buenas Prácticas Incluidas / Built-in Best Practices

- **Seguridad en S3:** Bloqueo total de acceso público (`aws_s3_bucket_public_access_block`), cifrado en reposo AES-256 (`SSE-S3`) y versionado habilitado.
- **IAM mínimo privilegio:** Rol con permisos acotados exclusivamente al bucket del Data Lake del proyecto.
- **Contenedor endurecido:** Imagen `python:3.12-slim` ejecutándose como usuario no-root con `HEALTHCHECK` nativo.
- **Validación automática:** GitHub Actions valida formato (`terraform fmt -check`) y sintaxis (`terraform validate`) en cada commit.

---

## 🚀 Inicio Rápido / Quickstart

### 1. Validar infraestructura con Terraform / Validate Terraform
```bash
cp terraform.tfvars.example terraform.tfvars
terraform init
terraform fmt -check
terraform validate
terraform plan
```

### 2. Ejecutar el microservicio contenedorizado / Run containerized service
```bash
docker build -t aws-cloud-starter-app .
docker run -p 8080:8080 aws-cloud-starter-app
# Probar / Test: http://localhost:8080/health
```

---

## 📂 Estructura / Project Structure

```text
aws-iac-cloud-starter/
├── main.tf                             # AWS VPC, S3 Data Lake, ECR & IAM Role
├── variables.tf                        # Typed & validated Terraform variables
├── outputs.tf                          # Exported resource IDs & ARNs
├── terraform.tfvars.example            # Example environment config
├── app.py                              # Minimal cloud-ready HTTP service (/health, /info)
├── Dockerfile                          # Non-root slim container image with HEALTHCHECK
└── .github/workflows/terraform-ci.yml  # Automated Terraform CI workflow
```

---

## 👤 Autor / Author

**Federico Moza** — Junior Developer · Cloud Engineer · AI Engineer · Data Engineer  
🌐 [federicomoza.github.io](https://federicomoza.github.io) · 🐙 [@federicomoza](https://github.com/federicomoza)
