## Plant Care Tracker - Backend 



##  Description

The backend for Plant Care Tracker provides a RESTful API to manage plants, maintenance schedules.  
It’s built with Django REST Framework, using PostgreSQL as the main database and JWT Authentication for secure user access.

---

##  Tech Stack

- Python
- Django & Django REST Framework
- PostgreSQL
- JWT Authentication

---

###### Setup Instructions 

# Clone the repo
git clone <https://git.generalassemb.ly/faisal-alotaibi/plant-care-tracker-backend>

# Create a virtual environment
pipenv install

# Activate environment
pipenv shell

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Start server
python manage.py runserver



#### API Endpoint :

| Method | Endpoint                  | Description                       |
| ------ | ------------------------- | --------------------------------- |
| GET    | /api/plants/              | Get all plants for logged-in user |
| POST   | /api/plants/              | Add a new plant                   |
| GET    | /api/plants/:id/          | Get single plant details          |
| PUT    | /api/plants/:id/          | Update plant                      |
| DELETE | /api/plants/:id/          | Delete plant                      |
| GET    | /api/plants/:id/schedules | Get plant schedules               |
| POST   | /api/plants/:id/schedules | Add plant schedule                |


## ERD diagram :

![alt text](ERD-PlantCareTracker.png)




###  Docker Setup 
Docker files are included in the project for backend and database setup.

 - ( docker-compose up --build )


## Related Repositories

- Frontend repo <https://git.generalassemb.ly/faisal-alotaibi/plant-care-tracker-frontend>

## Icebox Features

- Task completion check for schedules

- Email reminders for watering

- Dashboard view for all plants