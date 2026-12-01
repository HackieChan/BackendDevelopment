# Backend Development Portfolio

A course portfolio by Himanshu Sharma, featuring backend labs, theory modules, web experiments, and a Dockerized final project.

## Student

| Detail | Information |
| --- | --- |
| Name | Himanshu Sharma |
| Batch | 4 Core |
| SAP ID | 590014321 |
| Course | Backend Development (Lab + Theory + Docker Containerization) |
| Repository | [HackieChan/BackendDevelopment](https://github.com/HackieChan/BackendDevelopment) |
| Portfolio | [https://hackiechan.github.io/BackendDevelopment/](https://hackiechan.github.io/BackendDevelopment/) |

## Portfolio site

The self-contained `index.html` is the GitHub Pages landing page. It includes category filters, live search, project links, and a Docker command preview.

## Backend Lab Experiments

| # | Experiment | Focus |
| --- | --- | --- |
| 1 | [Personal Portfolio Web Page](./Backend%20Lab/Experiment1/) | HTML5 semantic structure |
| 2 | [CSS Styling & Advanced Layouts](./Backend%20Lab/Experiment2/) | External, internal, and inline CSS; selectors; Flexbox, Grid, animations |
| 3 | [Form Elements & Responsive UI](./Backend%20Lab/Experiment3/) | HTML5 forms and CSS3 |
| 4 | [Interactive Web Layouts](./Backend%20Lab/Experiment4/) | Responsive layouts with Bootstrap and Tailwind |
| 5 | [JavaScript DOM & Event Scripting](./Backend%20Lab/Experiment5/) | JavaScript logic, DOM, and events |
| 7 & 8 | [Dynamic Todo List Application](./Backend%20Lab/Experiment7%2C8/) | ES6, DOM manipulation, local state |
| 12 | [Server-Side Rendering](./Backend%20Lab/Experiment12/) | Node.js, Express, EJS |
| 12B | [Cookies & Sessions](./Backend%20Lab/Experiment12B/) | Express sessions, cookies, authentication flow |
| 13 | [MongoDB & Mongoose](./Backend%20Lab/Experiment13/) | NoSQL integration, schemas, CRUD |
| 15 | [Full-Stack Todo App](./Backend%20Lab/Experiment15/) | Python, Django MVT, ORM, SQLite |
| 15B | [Advanced Django & REST API](./Backend%20Lab/Experiment15B/) | Serializers, views, static assets |
| Exam 01B | [Eisenhower Matrix Priority Todo App](./Backend%20Lab/Exam01B/) | Four-quadrant prioritization with Express, EJS, and MongoDB |

## Backend Theory

| Module | Topics |
| --- | --- |
| Theory Class 1 | [Backend Architecture & HTTP Fundamentals](./Backend%20Theory/Theory_class1/) |
| Unit 1 | [Node.js, Express, Flask & FastAPI Routing](./Backend%20Theory/Unit1/) |
| Unit 2 | [Data Validation & ORMs](./Backend%20Theory/Unit2/) — Pydantic, SQLAlchemy, Mongoose |
| Unit 3 | [Custom Middleware & Request Pipelines](./Backend%20Theory/Unit3/) — Express and Django |
| Unit 4 | [Docker & FastAPI Student API](./Backend%20Theory/unit4/) |

## Final Project

- [FinalProject — Containerized Eisenhower Todo Matrix](./FinalProject/) — Python 3.11, Flask, Docker, Jinja2, and persistent JSON storage.
- [ToDo_app](./ToDo_app/) — Flask application and Docker setup.

From the repository root, enter the FinalProject folder and build the image:

```sh
cd FinalProject
docker build -t todo-app:v1 .
docker run -d --name todo-app -p 8080:3000 -v "$(pwd)/docker-data:/app/data" todo-app:v1
```

The bind mount keeps task data in the host's `docker-data` directory.

## Technologies

Python · Flask · Django · FastAPI · Node.js · Express · EJS · MongoDB · PostgreSQL · SQLite · SQLAlchemy · Mongoose · Docker · Git · REST APIs
