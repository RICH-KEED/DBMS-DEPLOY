# 🚌 DBMS Case Study - Driver Assignment System

**Database Management System Case Study**  
**Title:** Find drivers who are not assigned to any bus route  
**Student:** Abhineet  
**UID:** 24bcs10039  

## 📋 Project Overview

This Streamlit application demonstrates a practical implementation of database management concepts, specifically focusing on finding drivers who are not assigned to any bus route. The project showcases SQL query logic through an interactive web interface.

## 🎯 Problem Statement

In a bus transportation system, management needs to identify drivers who are currently not assigned to any bus route. This helps in:
- Resource optimization
- Identifying available drivers for new routes
- Personnel management
- Cost analysis

## 🔧 Features

### Core Functionality
- **Interactive Data Tables:** View Drivers and Bus Routes tables
- **Data Management:** Add/Remove drivers and bus routes through the UI
- **SQL Query Simulation:** Find unassigned drivers using SQL logic
- **Real-time Analytics:** Live metrics and statistics
- **Professional UI:** Modern, responsive design with custom styling

### Database Operations Demonstrated
1. **LEFT JOIN Query:** Primary method to find unassigned drivers
2. **NOT IN Query:** Alternative approach for the same problem
3. **Data Integrity:** Prevents deletion of assigned drivers
4. **Dynamic ID Generation:** Auto-increment functionality simulation

## 📊 Sample Data

### Drivers Table
| DriverID | Name     |
|----------|----------|
| 1        | Satpal   |
| 2        | Aman     |
| 3        | Pardeep  |
| 4        | Ravi     |

### Bus Routes Table
| RouteID | BusNumber   | AssignedDriverID |
|---------|-------------|------------------|
| 101     | PB10 AB123  | 1               |
| 102     | PB10 XY456  | 2               |

**Expected Result:** Drivers Pardeep (ID: 3) and Ravi (ID: 4) are unassigned.

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Installation Steps

1. **Clone/Download the project:**
   ```bash
   git clone <repository-url>
   cd DBMS-DEPLOY
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

4. **Access the application:**
   Open your web browser and go to `http://localhost:8501`

## 💻 SQL Queries Implemented

### Method 1: LEFT JOIN
```sql
SELECT d.DriverID, d.Name
FROM Drivers d
LEFT JOIN BusRoutes br ON d.DriverID = br.AssignedDriverID
WHERE br.AssignedDriverID IS NULL;
```

### Method 2: NOT IN
```sql
SELECT DriverID, Name
FROM Drivers
WHERE DriverID NOT IN (
    SELECT DISTINCT AssignedDriverID 
    FROM BusRoutes 
    WHERE AssignedDriverID IS NOT NULL
);
```

## 🎨 Application Sections

1. **Header & Case Study Info:** Project details and overview
2. **Database Tables:** Current data visualization
3. **Quick Stats:** Real-time metrics dashboard
4. **Data Management:** Add/Remove functionality
5. **Query Execution:** SQL simulation and results
6. **Analysis Dashboard:** Detailed insights

## 📱 User Interface

- **Responsive Design:** Works on desktop and mobile devices
- **Modern Styling:** Custom CSS with gradient backgrounds
- **Interactive Elements:** Forms, buttons, and real-time updates
- **Data Visualization:** Clean tables and metrics cards
- **Professional Layout:** Multi-column responsive design

## 🧪 Testing the Application

### Test Scenarios
1. **Initial State:** Verify Pardeep and Ravi are unassigned
2. **Add Driver:** Create new driver and confirm they appear as unassigned
3. **Assign Driver:** Create route with driver assignment
4. **Remove Route:** Delete route and verify driver becomes unassigned
5. **Data Integrity:** Try to delete assigned driver (should fail)

## 📚 Educational Value

This project demonstrates:
- **SQL Concepts:** JOINs, subqueries, NULL handling
- **Database Design:** Primary keys, foreign keys, relationships
- **Data Integrity:** Referential integrity constraints
- **Web Development:** Modern UI/UX with Streamlit
- **Python Programming:** Data structures, functions, state management

## 🔍 Technical Implementation

- **Frontend:** Streamlit framework
- **Data Storage:** Python lists/dictionaries (in-memory)
- **Styling:** Custom CSS with modern design principles
- **State Management:** Streamlit session state
- **Data Validation:** Input validation and error handling

## 📈 Future Enhancements

- Database integration (SQLite/PostgreSQL)
- Advanced filtering and search
- Data export functionality
- User authentication
- Audit trail logging
- Advanced analytics and reporting

## 👨‍💻 Developer Information

**Student:** Abhineet  
**University ID:** 24bcs10039  
**Course:** Database Management Systems  
**Project Type:** Case Study Implementation  

---

*This project demonstrates practical application of database concepts through an interactive web interface, showcasing both theoretical understanding and practical implementation skills.* 