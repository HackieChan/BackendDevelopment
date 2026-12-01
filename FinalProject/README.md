# FinalProject: Containerized Eisenhower Todo Matrix

- **Student Name:** Himanshu Sharma
- **Batch:** 4 Core
- **SAP ID:** 590014321

## 1. Application Description
An Eisenhower Todo Matrix web application built with Python and Flask that categorizes tasks into four quadrants (Important & Urgent, Important & Not Urgent, Not Important & Urgent, and Not Important & Not Urgent). It supports Create, View, Update (Complete/Undo), and Delete operations, storing persistent data in /app/data/tasks.json.

## 2. Technologies Used
- Backend: Python 3.11, Flask
- Frontend: HTML5, CSS3, Jinja2
- Storage: Persistent JSON storage (/app/data/tasks.json mapped to docker-data/)
- Containerization: Docker

## 3. Local Setup Instructions
git clone https://github.com/HackieChan/BackendDevelopment.git
cd BackendDevelopment/ToDo_app
mkdir docker-data

## 4. Docker Image Build Command
docker build -t todo-app:v1 .

## 5. Docker Run Command
docker run -d --name todo-app -p 8080:3000 -v "C:\Users\happy\Downloads\BackendDevelopment-master\ToDo_app/docker-data:/app/data" todo-app:v1

## 6. Application URL
http://localhost:8080

## 7. Volume Mapping Explanation
-v "C:\Users\happy\Downloads\BackendDevelopment-master\ToDo_app/docker-data:/app/data" mounts the local docker-data folder on the host to /app/data inside the container so tasks.json persists even if the container is deleted.

## 8. Data Persistence Test Instructions
1. Open http://localhost:8080 and add 2-3 tasks.
2. Check docker-data/tasks.json on the host machine.
3. Stop and remove the container: docker stop todo-app && docker rm todo-app
4. Recreate the container: docker run -d --name todo-app -p 8080:3000 -v "C:\Users\happy\Downloads\BackendDevelopment-master\ToDo_app/docker-data:/app/data" todo-app:v1
5. Refresh http://localhost:8080 and verify all tasks are still present.

## 9. Useful Docker Commands
- docker build -t todo-app:v1 .
- docker images
- docker ps
- docker logs todo-app
- docker exec -it todo-app ls -la /app/data
- docker stop todo-app
- docker rm todo-app
