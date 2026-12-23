# Project Name
The Plant Diary
## Overview

This repository contains the Python, Django and Postgres backend for **The Plant Diary**.

## Technologies Used
1. python
2. javascript
3. Django
4. Postgres

## Features

- User registration
- User login and logout
- Authentication middleware
- CRUD API endpoints
- Ownership-based data isolation (private plants, logs, and reminders)
- Plant creation, listing, detail inspection (species, notes, care history), editing, and deletion
- Care action logging (e.g., watering) with timestamps
- Plant care history / log viewing
- Care reminder creation, upcoming reminders feed, completion toggling, and deletion



## Getting Started

### Prerequisites

Install:

- python
- postgres

## Installation




## Installation

### 1. Clone the repository

```bash
git https://github.com/shaidaamo/project-4
cd project-4
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create the environment file

Create `.env` in the root directory:

```env
DB_NAME=your-database-name
DB_PASSWORD=your-database-password
```


### 4. Start the development server

```bash
python manage.py runserver
```



## Database Models

### User

| Field       | Type   | Rules                       |
| ----------- | ------ | --------------------------- |
| `username`  | String | Required, unique, trimmed   |
| `email`     | String | Required, unique, lowercase |
| `password`  | String | Required, hashed            |
| `role`      | String | `user` or `admin`           |
| `created_at` | Date   | Generated automatically     |
| `updated_at` | Date   | Generated automatically     |

### Plant
| Field       | Type   | Rules                       |
| ----------- | ------ | --------------------------- |
| `name`  | String | Required  |
| `species`     | String | Required |
| `date_added`  | Date |          Required   |
| `notes`      | String |            |
| `photo` | String   |      |
| `owner` | ObjectId   | ref: `User`     |

### CareLog
| Field       | Type   | Rules                       |
| ----------- | ------ | --------------------------- |
| `plantname`  | ObjectId | ref: `Plant`  |
| `care_type`     | String | Required |
| `care_date`  | Date |          Required   |
| `log_notes`      | String |            |

### Reminders
| Field       | Type   | Rules                       |
| ----------- | ------ | --------------------------- |
| `plant_rem`  | ObjectId | ref: `Plant`  |
| `rem_care_type`     | String | Required |
| `rem_date`  | Date |          Required   |
| `rem_notes`      | String |            |
| `is_completed`      | Boolean |            |

## User Stories
1. As a user, I want to sign up, so that I can have my own account.
2. As a user, I want to log in, so that I can access my plants.
3. As a user, I want to log out, so that nobody else can use my account.
4. As a user, I want to add a plant, so that I can keep track of it.
5. As a user, I want to see a list of my plants, so that I know what I have.
6. As a user, I want to view a plant's details, so that I can see its species, notes and care history.
7. As a user, I want to edit a plant, so that its information stays correct.
8. As a user, I want to delete a plant, so that I can remove one I no longer have.
9. As a user, I want to record care such as watering, so that I remember what I did and when.
10. As a user, I want to see a plant's care logs, so that I know when it was last looked after.
11. As a user, I want to add a reminder for a plant, so that I don't forget its care.
12. As a user, I want to see my upcoming reminders, so that I know what to do next.
13. As a user, I want to mark a reminder as completed, so that I know it's done.
14. As a user, I want to delete a reminder, so that I can remove one I no longer need.
15. As a user, I want only me to see and change my plants, so that my information is safe.


## Entity Relationships

![Entity Relationships](<Project 4.jpg>)