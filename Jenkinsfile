pipeline {
    agent any
    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }
    triggers { pollSCM('H/5 * * * *') }
    stages {
        stage('Clonacion del repositorio') {
            steps { checkout scm }
        }
        stage('Instalacion de dependencias') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/python -m pip install -r requirements.txt'
            }
        }
        stage('Ejecucion de pruebas') {
            steps { sh '.venv/bin/python -m pytest -v' }
        }
        stage('Construccion del proyecto') {
            steps {
                sh '.venv/bin/python construir.py'
                archiveArtifacts artifacts: 'dist/calculadora.zip', fingerprint: true
            }
        }
        stage('Simulacion de despliegue') {
            steps {
                echo 'Despliegue realizado correctamente en ambiente de pruebas'
            }
        }
    }
}
