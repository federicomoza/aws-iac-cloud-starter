output "vpc_id" {
  description = "ID of the provisioned AWS VPC."
  value       = aws_vpc.main.id
}

output "public_subnet_id" {
  description = "ID of the public subnet."
  value       = aws_subnet.public.id
}

output "private_subnet_id" {
  description = "ID of the private subnet."
  value       = aws_subnet.private.id
}

output "data_lake_bucket_name" {
  description = "Name of the encrypted S3 Data Lake bucket."
  value       = aws_s3_bucket.data_lake.bucket
}

output "ecr_repository_url" {
  description = "Amazon ECR repository URL for container images."
  value       = aws_ecr_repository.app.repository_url
}

output "workload_role_arn" {
  description = "ARN of the least-privilege IAM role for cloud workloads."
  value       = aws_iam_role.workload.arn
}
