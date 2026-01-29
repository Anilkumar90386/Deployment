pipeline {
    agent any

    stages {

        stage('Clone Repo') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/Anilkumar90386/Deployment.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t chatbot-backend-image .'
            }
        }

        stage('Deploy Backend') {
            steps {
                sh '''
                docker stop chatbot-backend || true
                docker rm chatbot-backend || true

                docker run -d \
                  --restart unless-stopped \
                  --name chatbot-backend \
                  --env-file .env \
                  --network chatbot-net \
                  -p 9002:9002 \
                  chatbot-backend-image
                '''
            }
        }
    }
}
