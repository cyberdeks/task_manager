# Task Manager (Python + Tkinter + SQLite)

Simple task manager application built with **Python**, **Tkinter**, and **SQLite**.  
This project demonstrates how to create a desktop application with a graphical interface connected to a local database.

## Features

- Add new tasks
- List all tasks
- Mark tasks as completed
- Delete tasks
- Data stored locally using SQLite
- Automatic task loading when the application starts

## Technologies Used

- Python
- Tkinter (GUI)
- SQLite (database)

## How the Application Works

Each task is stored in a SQLite database with the following fields:

- **id** → unique identifier
- **tarefa** → task description
- **status** → task status (Pendente / Concluído)

The interface allows the user to manage tasks through buttons that perform database operations such as **INSERT**, **SELECT**, **UPDATE**, and **DELETE**.

## How to Run the Project

1. Install Python (version 3 recommended)

2. Clone the repository

3. Enter the project folder

4. Run the program

![App Screenshot](gerenciador_tarefas.jpg)

## Learning Goals

This project was created to practice:

- GUI development with Tkinter
- SQLite database integration
- CRUD operations in Python
- Basic desktop application structure

## Author

Werner Krause Soares