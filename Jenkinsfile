pipeline {
    agent any

    parameters {
        string(
            name: 'DOCKERHUB_REPO',
            defaultValue: 'vignesh1130/devops-app',
            description: 'Public Docker Hub repository for the image (username/repository)'
        )
        string(
            name: 'APP_HOST',
            defaultValue: '172.31.32.67',
            description: 'Public or private IPv4 address of the app VM, reachable from Jenkins'
        )
    }

    stages {
        stage('Build') {
            steps {
                script {
                    if (!(params.DOCKERHUB_REPO ==~ /^[a-z0-9][a-z0-9._-]*\/[a-z0-9][a-z0-9._-]*$/)) {
                        error('DOCKERHUB_REPO must be a Docker Hub username/repository.')
                    }
                    env.IMAGE = "${params.DOCKERHUB_REPO}:${env.BUILD_NUMBER}"
                }
                sh 'docker build --tag "$IMAGE" .'
            }
        }

        stage('Push') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKERHUB_USERNAME',
                    passwordVariable: 'DOCKERHUB_PASSWORD'
                )]) {
                    sh '''
                        trap 'docker logout >/dev/null 2>&1 || true' EXIT
                        printf '%s' "$DOCKERHUB_PASSWORD" |
                            docker login --username "$DOCKERHUB_USERNAME" --password-stdin
                        docker push "$IMAGE"
                    '''
                }
            }
        }

        stage('Deploy') {
            steps {
                script {
                    if (!(params.APP_HOST ==~ /^(?:(?:25[0-5]|2[0-4][0-9]|1?[0-9]?[0-9])\.){3}(?:25[0-5]|2[0-4][0-9]|1?[0-9]?[0-9])$/)) {
                        error('APP_HOST must be set to the app VM IPv4 address.')
                    }
                }
                sshagent(credentials: ['app-server-ssh-key']) {
                    sh '''
                        ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new \
                            "ubuntu@$APP_HOST" \
                            "docker pull '$IMAGE' &&
                             (docker stop devops-app >/dev/null 2>&1 || true) &&
                             (docker rm devops-app >/dev/null 2>&1 || true) &&
                             docker run -d --name devops-app --restart unless-stopped -p 80:5000 '$IMAGE'"
                    '''
                }
            }
        }
    }
}
