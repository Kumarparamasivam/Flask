# Inventory Management Web Application

A professional Flask-based inventory management system with MySQL/SQLite database support, featuring product tracking, location management, and movement recording with real-time balance calculations.

## Features

- **Product Management**: Add, edit, view, and manage products with descriptions
- **Location Management**: Create and manage warehouse locations
- **Movement Tracking**: Record product movements between locations with timestamps
- **Balance Reports**: Real-time calculation of product quantities at each location
- **Professional UI**: Clean Bootstrap-based interface with responsive design
- **Database Support**: SQLite (default) or MySQL support

## Database Schema

### Product Table
- `product_id` (Primary Key)
- `name` (Unique, Required)
- `description` (Optional)

### Location Table
- `location_id` (Primary Key)
- `name` (Unique, Required)

### ProductMovement Table
- `movement_id` (Primary Key)
- `timestamp` (DateTime, Auto-generated)
- `from_location` (Foreign Key, Nullable for inbound)
- `to_location` (Foreign Key, Nullable for outbound)
- `product_id` (Foreign Key, Required)
- `qty` (Integer, Required)

## Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Setup Steps

1. **Clone or download the project**
   ```bash
   cd flask_project
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`

4. **Install dependencies**
   ```bash
   pip install flask flask-sqlalchemy flask-migrate
   ```

5. **Initialize the database**
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

6. **Run the application**
   ```bash
   python run.py
   ```

7. **Access the application**
   Open your browser and go to `http://localhost:5000`

## Usage

### Getting Started

1. **Add Products**: Start by creating 3-4 products (e.g., Laptop, Mouse, Keyboard, Monitor)
2. **Add Locations**: Create 3-4 locations (e.g., Warehouse A, Warehouse B, Store Front, Shipping)
3. **Record Movements**: Add 20+ product movements to simulate inventory flow

### Navigation

- **Dashboard**: View product balances across all locations
- **Products**: Manage product catalog
- **Locations**: Manage warehouse locations
- **Movements**: Track all product movements

### Sample Data

#### Products
- Laptop
- Mouse
- Keyboard
- Monitor

#### Locations
- Warehouse A
- Warehouse B
- Store Front
- Shipping Department

#### Sample Movements
- 10 Laptops from Warehouse A to Store Front
- 5 Mice from Warehouse B to Store Front
- 8 Keyboards from Warehouse A to Shipping
- 3 Monitors from Warehouse B to Store Front
- etc.

## API Endpoints

- `/` - Dashboard (balance report)
- `/products/` - Product list
- `/products/add` - Add new product
- `/products/edit/<id>` - Edit product
- `/products/view/<id>` - View product details
- `/locations/` - Location list
- `/locations/add` - Add new location
- `/locations/edit/<id>` - Edit location
- `/locations/view/<id>` - View location details
- `/movements/` - Movement list
- `/movements/add` - Add new movement
- `/movements/edit/<id>` - Edit movement
- `/movements/view/<id>` - View movement details

## Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)
*Main dashboard showing product balances by location*

### Product Management
![Products](screenshots/products.png)
*Product listing and management interface*

### Add Product Movement
![Add Movement](screenshots/add_movement.png)
*Form for recording product movements between locations*

## Project Structure

```
flask_project/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── models.py            # SQLAlchemy models
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── product_routes.py    # Product CRUD operations
│   │   ├── location_routes.py   # Location CRUD operations
│   │   ├── movement_routes.py   # Movement CRUD operations
│   │   └── dashboard_routes.py  # Balance calculation and dashboard
│   └── templates/
│       ├── base.html            # Base template with Bootstrap
│       ├── dashboard/
│       │   └── index.html       # Dashboard with balance report
│       ├── products/
│       │   ├── list.html        # Product listing
│       │   ├── add_edit.html    # Add/Edit product form
│       │   └── view.html        # Product details
│       ├── locations/
│       │   ├── list.html        # Location listing
│       │   ├── add_edit.html    # Add/Edit location form
│       │   └── view.html        # Location details
│       └── movements/
│           ├── list.html        # Movement listing
│           ├── add_edit.html    # Add/Edit movement form
│           └── view.html        # Movement details
├── config.py               # Configuration settings
├── run.py                  # Application entry point
├── README.md               # This file
└── app.db                  # SQLite database (created automatically)
```

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Database**: SQLAlchemy ORM with SQLite/MySQL support
- **Frontend**: Bootstrap 5, HTML5, CSS3
- **Migration**: Flask-Migrate for database schema management

## Database Configuration

### SQLite (Default)
No additional configuration required. Database file `app.db` is created automatically.

### MySQL
Update `config.py`:
```python
SQLALCHEMY_DATABASE_URI = 'mysql://username:password@localhost/db_name'
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For questions or issues, please check the Flask documentation or create an issue in the repository.
"# Flask" 
