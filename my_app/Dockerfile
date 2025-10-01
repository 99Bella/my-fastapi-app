name: Python CI/CD with Docker

# Trigger the workflow on every push to the main branch
on:
  push:
    branches:
      - main

jobs:
  # The Continuous Integration job
  build_and_test:
    runs-on: ubuntu-latest  # Use a GitHub-hosted runner

    steps:
      - name: Checkout repository
        uses: actions/checkout@v3

      - name: Build Docker image
        run: docker build -t my-fastapi-app .

      - name: Run tests
        # The 'my-fastapi-app' image is built on the same runner
        run: docker run my-fastapi-app pytest

  # The Continuous Deployment job
  deploy:
    runs-on: ubuntu-latest
    needs: build_and_test  # This job will only run if the build and test job passes
    
    steps:
      - name: Checkout repository
        uses: actions/checkout@v3

      - name: Log in to Docker Hub
        # Action to securely log in to a Docker registry
        uses: docker/login-action@v2
        with:
          username: ${{ secrets.DOCKER_USERNAME }}
          password: ${{ secrets.DOCKER_TOKEN }}

      - name: Build and push Docker image
        id: docker_build_and_push
        run: |
          # Use the commit SHA as an image tag for unique versions
          IMAGE_TAG=${GITHUB_SHA::7}
          docker build -t your-dockerhub-username/my-fastapi-app:$IMAGE_TAG .
          docker push your-dockerhub-username/my-fastapi-app:$IMAGE_TAG

      - name: Deploy to Server via SSH
        # This is a placeholder for your actual deployment command
        uses: appleboy/ssh-action@v0.1.7
        with:
          host: ${{ secrets.SSH_HOST }}
          username: ${{ secrets.SSH_USERNAME }}
          key: ${{ secrets.SSH_PRIVATE_KEY }}
          script: |
            # Pull the new image and restart the service
            docker pull your-dockerhub-username/my-fastapi-app:${{ github.sha::7 }}
            docker-compose up -d --no-deps my-app-service