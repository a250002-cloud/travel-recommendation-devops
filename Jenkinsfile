pipeline {
    agent any

    environment {
        IMAGE_NAME = "travelapp"
    }

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                url: 'https://github.com/a250002-cloud/travel-recommendation-devops.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat "docker build -t %IMAGE_NAME% ."
            }
        }

        stage('Deploy Using Ansible') {
            steps {
                bat "wsl -d Ubuntu ansible-playbook ansible/deploy.yml -i ansible/inventory.ini"
            }
        }
    }

    post {
        always {
            echo 'Pipeline finished'
        }

        success {
            echo 'Deployment successful'
        }

        failure {
            echo 'Pipeline failed'
        }
    }
}