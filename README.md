# Calculadora CI/CD
Aplicación web de operaciones básicas con Python y Flask. Proyecto académico de Técnicas de Despliegue.

## Ejecución local (Windows PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```
Abrir http://127.0.0.1:5000. Para detener la aplicación, Ctrl+C.

## Pruebas y construcción
```powershell
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe construir.py
```
Se crea el artefacto `dist/calculadora.zip` con código, plantilla y requisitos. No representa un despliegue real.

## GitHub Actions
El workflow `.github/workflows/ci.yml` se activa con un push a `main` o manualmente desde Actions. Ejecuta las cinco etapas y guarda el artefacto.

## Jenkins (Docker)
Desde la raíz del proyecto, con Docker Desktop iniciado en modo contenedores Linux:
```powershell
docker build -t jenkins-python -f Dockerfile.jenkins .
docker run -d --name jenkins-cicd -p 127.0.0.1:8080:8080 -v jenkins_cicd_home:/var/jenkins_home jenkins-python
docker exec jenkins-cicd cat /var/jenkins_home/secrets/initialAdminPassword
```
Abrir http://localhost:8080, configurar Jenkins, instalar los plugins sugeridos y crear un Pipeline con definición Pipeline script from SCM, Git, URL del repositorio, rama `*/main`, Script Path `Jenkinsfile`. Ejecutar Build Now una vez; el pipeline comprueba cambios del repositorio aproximadamente cada 5 minutos.

## Etapas
1. Clonar repositorio.
2. Instalar dependencias.
3. Ejecutar seis pruebas unitarias.
4. Comprobar sintaxis y empaquetar la aplicación.
5. Mostrar mensaje de simulación de despliegue.
