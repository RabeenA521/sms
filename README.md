# Student Management System - DevOps Pipeline

Flask CRUD app (add, view, update, delete students) taken through Git/GitHub,
GitHub Actions CI, Docker/Compose, Terraform (Docker provider) and Ansible.

Run tests:       pip install -r requirements.txt && pytest -v
Run with Docker: docker compose up -d --build   then open http://localhost:8000
Terraform:       cd terraform && terraform init && terraform apply
Ansible:         cd ansible && ansible-playbook playbooks/site.yml
