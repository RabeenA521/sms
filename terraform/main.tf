terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

variable "container_name" {
  description = "Name of the web container"
  type        = string
  default     = "sms-web-server"
}

variable "external_port" {
  description = "Port on the host machine"
  type        = number
  default     = 8081
}

resource "docker_network" "sms" {
  name = "sms-network"
}

resource "docker_volume" "web_data" {
  name = "sms-web-data"
}

resource "docker_image" "nginx" {
  name         = "nginx:alpine"
  keep_locally = true
}

resource "docker_container" "web" {
  name  = var.container_name
  image = docker_image.nginx.image_id

  ports {
    internal = 80
    external = var.external_port
  }

  networks_advanced {
    name = docker_network.sms.name
  }

  volumes {
    volume_name    = docker_volume.web_data.name
    container_path = "/usr/share/nginx/html"
  }
}

output "container_name" {
  description = "Name of the running container"
  value       = docker_container.web.name
}

output "url" {
  description = "URL to open in the browser"
  value       = "http://localhost:${var.external_port}"
}
