# Smart Equipment Monitoring System

A beginner-friendly Python project that demonstrates the four pillars of Object-Oriented Programming through a simple industrial equipment monitoring system.

Engineers can view equipment, assign assets, create maintenance requests, send notifications, and export dashboard data for a lightweight HTML/CSS/JavaScript frontend.

## Why This Project Was Built

This project was built as a practical OOP learning example. Instead of using abstract textbook examples, it models a real-world industrial workflow: equipment has status, engineers own assignments, requests connect people to assets, and notifications are sent through different channels.

The code is intentionally small, typed, and modular so beginners can read it file by file.

## OOP Concepts Demonstrated

### Encapsulation

The `Equipment` class stores status in a private attribute called `__status`. Other code reads and updates it through `get_status()` and `set_status()`.

This protects the object from invalid status values and keeps status-changing rules in one place.

### Inheritance

`Pump`, `Valve`, and `Sensor` inherit from the abstract `Equipment` class.

They reuse shared fields and methods such as `equipment_id`, `name`, `location`, `get_status()`, `set_status()`, and `display_details()`.

### Polymorphism

Each equipment subclass implements `perform_maintenance()` differently:

- `Pump` checks seals, pressure, and bearings.
- `Valve` checks actuator response and valve alignment.
- `Sensor` handles calibration and signal accuracy.

The notification classes also demonstrate polymorphism because `EmailNotification`, `SMSNotification`, and `TeamsNotification` all use the same `send()` method name with different behavior.

### Abstraction

`Equipment` is an abstract base class created with `ABC`. It defines the required method `perform_maintenance()` but does not provide the final behavior.

This means every concrete equipment type must provide its own maintenance implementation.

## Constructors

Constructors are used with the `__init__()` method in every main class.

Examples:

- `Equipment` initializes ID, name, location, and status.
- `Engineer` initializes ID, name, and an empty assignment list.
- `MaintenanceRequest` initializes request ID, equipment, engineer, priority, and status.
- `Notification` initializes the recipient.

## Composition

Composition means one object contains or works with other objects.

This project shows composition in two places:

- `Engineer` has a list of assigned `Equipment` objects.
- `MaintenanceRequest` contains one `Equipment` object and one `Engineer` object.

## Folder Structure

```text
equipment-monitor/
├── README.md
├── main.py
├── equipment.py
├── engineer.py
├── maintenance.py
├── notification.py
├── utils.py
├── dashboard_data.json
├── tests/
│   └── test_equipment.py
└── frontend/
    ├── index.html
    ├── style.css
    └── script.js
```

`dashboard_data.json` is generated when you run `main.py`.

## How To Run The Backend

From the project folder:

```bash
python main.py
```

This will:

- create sample equipment
- assign equipment to engineers
- create maintenance requests
- print demo output in the terminal
- generate `dashboard_data.json`

## How To Run Tests

From the project folder:

```bash
python -m unittest discover
```

The tests cover:

- equipment status updates
- maintenance method behavior
- engineer assignment
- maintenance request creation

## How To Open The Frontend

Open this file in your browser:

```text
frontend/index.html
```

The frontend first tries to load `dashboard_data.json`. If the browser blocks direct file loading, it uses sample JavaScript data automatically.

For a smoother local experience, you can run a simple web server from the project folder:

```bash
python -m http.server 8000
```

Then visit:

```text
http://localhost:8000/frontend/
```

## Future Improvements

- Add a FastAPI backend
- Add a database
- Add authentication
- Add real-time sensor data
- Deploy using Docker

## LinkedIn Post Draft

I built a beginner-friendly Python project called **Smart Equipment Monitoring System** to practice Object-Oriented Programming in a realistic industrial use case.

The project demonstrates encapsulation, inheritance, polymorphism, and abstraction using equipment types like pumps, valves, and sensors. It also includes engineers, maintenance requests, notifications, unit tests, JSON dashboard data, and a simple frontend dashboard built with HTML, CSS, and JavaScript.

What I liked most about this project is that it connects core programming concepts to a practical workflow engineers can understand: monitor equipment, identify issues, assign work, and trigger maintenance actions.

Next steps would be adding a FastAPI backend, database storage, authentication, real-time sensor data, and Docker deployment.

#Python #ObjectOrientedProgramming #SoftwareEngineering #IndustrialAutomation #GitHubProjects #LearningInPublic
