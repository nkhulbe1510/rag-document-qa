  # Creates all AWS infrastructure:

  # S3 bucket — stores uploaded PDFs
  resource "aws_s3_bucket" "documents" {
    bucket = "rag-documents-bucket"
  }

  # ECR — stores Docker images
  resource "aws_ecr_repository" "rag_api" {
    name = "rag-api"
  }

  # ECS Cluster — runs your containers
  resource "aws_ecs_cluster" "main" {
    name = "rag-cluster"
  }

  # ECS Task Definition — defines your container
  resource "aws_ecs_task_definition" "rag_api" {
    family                   = "rag-api"
    requires_compatibilities = ["FARGATE"]
    network_mode             = "awsvpc"
    cpu                      = 512
    memory                   = 1024

    container_definitions = jsonencode([{
      name  = "rag-api"
      image = "${aws_ecr_repository.rag_api.repository_url}:latest"
      portMappings = [{
        containerPort = 8000
        protocol      = "tcp"
      }]
      environment = [
        { name = "PINECONE_INDEX_NAME", value = "rag-documents" }
      ]
      secrets = [
        { name = "OPENAI_API_KEY",   valueFrom = aws_secretsmanager_secret.openai.arn },
        { name = "PINECONE_API_KEY", valueFrom = aws_secretsmanager_secret.pinecone.arn }
      ]
    }])
  }

  # ECS Service — keeps containers running
  resource "aws_ecs_service" "rag_api" {
    name            = "rag-api"
    cluster         = aws_ecs_cluster.main.id
    task_definition = aws_ecs_task_definition.rag_api.arn
    desired_count   = 1
    launch_type     = "FARGATE"

    network_configuration {
      subnets          = var.subnet_ids
      security_groups  = [var.security_group_id]
      assign_public_ip = true
    }
  }
  