import streamlit as st
import pandas as pd
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="DBMS Case Study - Driver Assignment",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1.5rem;
        color: white;
        text-align: center;
    }
    .main-header h1 {
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
    }
    .main-header h3 {
        font-size: 1.2rem;
        margin-bottom: 0.3rem;
        font-weight: normal;
    }
    .main-header p {
        font-size: 0.9rem;
        margin: 0;
    }
    .data-table {
        border-radius: 10px;
        overflow: hidden;
    }
    .metric-card {
        background-color: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        text-align: center;
    }
    
    /* Mobile responsiveness */
    @media (max-width: 768px) {
        .main-header {
            padding: 1rem;
        }
        .main-header h1 {
            font-size: 1.4rem;
        }
        .main-header h3 {
            font-size: 1rem;
        }
        .main-header p {
            font-size: 0.8rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🚌 DATABASE MANAGEMENT SYSTEM CASE STUDY</h1>
    <h3>Find drivers who are not assigned to any bus route</h3>
    <p><strong>BY:</strong> Abhineet | <strong>UID:</strong> 24bcs10039</p>
</div>
""", unsafe_allow_html=True)

# Case Study Information
st.markdown("""
<div style="background-color: #f8f9fa; padding: 1rem; border-radius: 8px; border-left: 4px solid #667eea; margin-bottom: 1.5rem; color: #333;">
    <h5 style="color: #667eea; margin-bottom: 0.5rem;">📋 Case Study Overview</h5>
    <p style="margin: 0.3rem 0; font-size: 0.9rem; color: #555;"><strong>Problem:</strong> Find drivers not assigned to bus routes</p>
    <p style="margin: 0.3rem 0; font-size: 0.9rem; color: #555;"><strong>Method:</strong> SQL LEFT JOIN & NOT IN queries</p>
    <p style="margin: 0.3rem 0; font-size: 0.9rem; color: #555;"><strong>Value:</strong> Resource optimization & availability tracking</p>
</div>
""", unsafe_allow_html=True)

# Initialize session state for data storage
if 'drivers' not in st.session_state:
    st.session_state.drivers = [
        {"DriverID": 1, "Name": "Satpal"},
        {"DriverID": 2, "Name": "Aman"},
        {"DriverID": 3, "Name": "Pardeep"},
        {"DriverID": 4, "Name": "Ravi"}
    ]

if 'bus_routes' not in st.session_state:
    st.session_state.bus_routes = [
        {"RouteID": 101, "BusNumber": "PB10 AB123", "AssignedDriverID": 1},
        {"RouteID": 102, "BusNumber": "PB10 XY456", "AssignedDriverID": 2}
    ]

# Function to get next driver ID
def get_next_driver_id():
    if not st.session_state.drivers:
        return 1
    return max(driver["DriverID"] for driver in st.session_state.drivers) + 1

# Function to get next route ID
def get_next_route_id():
    if not st.session_state.bus_routes:
        return 101
    return max(route["RouteID"] for route in st.session_state.bus_routes) + 1

# Function to find unassigned drivers
def find_unassigned_drivers():
    assigned_driver_ids = {route["AssignedDriverID"] for route in st.session_state.bus_routes if route["AssignedDriverID"]}
    unassigned_drivers = [driver for driver in st.session_state.drivers if driver["DriverID"] not in assigned_driver_ids]
    return unassigned_drivers

# Main layout
col1, col2 = st.columns([2, 1])

with col1:
    # Display current data
    st.header("📊 Current Database Tables")
    
    tab1, tab2 = st.tabs(["👥 Drivers Table", "🚌 Bus Routes Table"])
    
    with tab1:
        st.subheader("Drivers")
        if st.session_state.drivers:
            drivers_df = pd.DataFrame(st.session_state.drivers)
            st.dataframe(drivers_df, use_container_width=True, hide_index=True)
        else:
            st.info("No drivers in the database.")
    
    with tab2:
        st.subheader("Bus Routes")
        if st.session_state.bus_routes:
            routes_df = pd.DataFrame(st.session_state.bus_routes)
            st.dataframe(routes_df, use_container_width=True, hide_index=True)
        else:
            st.info("No bus routes in the database.")

with col2:
    # Metrics
    st.header("📈 Quick Stats")
    
    col_metric1, col_metric2 = st.columns(2)
    with col_metric1:
        st.metric("Total Drivers", len(st.session_state.drivers))
    with col_metric2:
        st.metric("Total Routes", len(st.session_state.bus_routes))
    
    unassigned_count = len(find_unassigned_drivers())
    assigned_count = len(st.session_state.drivers) - unassigned_count
    
    col_metric3, col_metric4 = st.columns(2)
    with col_metric3:
        st.metric("Assigned", assigned_count, delta=None)
    with col_metric4:
        st.metric("Unassigned", unassigned_count, delta=None)

# Data Management Section
st.header("🔧 Data Management")

col_add, col_remove = st.columns(2)

with col_add:
    st.subheader("➕ Add Data")
    
    add_tab1, add_tab2 = st.tabs(["Add Driver", "Add Bus Route"])
    
    with add_tab1:
        with st.form("add_driver_form"):
            driver_name = st.text_input("Driver Name", placeholder="Enter driver name")
            if st.form_submit_button("Add Driver"):
                if driver_name.strip():
                    new_driver = {
                        "DriverID": get_next_driver_id(),
                        "Name": driver_name.strip()
                    }
                    st.session_state.drivers.append(new_driver)
                    st.success(f"Driver '{driver_name}' added successfully!")
                    st.rerun()
                else:
                    st.error("Please enter a valid driver name.")
    
    with add_tab2:
        with st.form("add_route_form"):
            bus_number = st.text_input("Bus Number", placeholder="e.g., PB10 AB123")
            assigned_driver_id = st.selectbox(
                "Assigned Driver (Optional)",
                options=[None] + [driver["DriverID"] for driver in st.session_state.drivers],
                format_func=lambda x: "No Assignment" if x is None else f"Driver {x} - {next(d['Name'] for d in st.session_state.drivers if d['DriverID'] == x)}"
            )
            if st.form_submit_button("Add Bus Route"):
                if bus_number.strip():
                    new_route = {
                        "RouteID": get_next_route_id(),
                        "BusNumber": bus_number.strip(),
                        "AssignedDriverID": assigned_driver_id
                    }
                    st.session_state.bus_routes.append(new_route)
                    st.success(f"Bus route '{bus_number}' added successfully!")
                    st.rerun()
                else:
                    st.error("Please enter a valid bus number.")

with col_remove:
    st.subheader("➖ Remove Data")
    
    remove_tab1, remove_tab2 = st.tabs(["Remove Driver", "Remove Route"])
    
    with remove_tab1:
        if st.session_state.drivers:
            driver_to_remove = st.selectbox(
                "Select Driver to Remove",
                options=st.session_state.drivers,
                format_func=lambda x: f"ID: {x['DriverID']} - {x['Name']}"
            )
            if st.button("Remove Driver"):
                # Check if driver is assigned to any route
                is_assigned = any(route["AssignedDriverID"] == driver_to_remove["DriverID"] for route in st.session_state.bus_routes)
                if is_assigned:
                    st.error("Cannot remove driver. Driver is assigned to a bus route!")
                else:
                    st.session_state.drivers.remove(driver_to_remove)
                    st.success(f"Driver '{driver_to_remove['Name']}' removed successfully!")
                    st.rerun()
        else:
            st.info("No drivers to remove.")
    
    with remove_tab2:
        if st.session_state.bus_routes:
            route_to_remove = st.selectbox(
                "Select Route to Remove",
                options=st.session_state.bus_routes,
                format_func=lambda x: f"Route {x['RouteID']} - {x['BusNumber']}"
            )
            if st.button("Remove Route"):
                st.session_state.bus_routes.remove(route_to_remove)
                st.success(f"Route '{route_to_remove['BusNumber']}' removed successfully!")
                st.rerun()
        else:
            st.info("No routes to remove.")

# Main Query Section
st.header("🔍 Find Unassigned Drivers")

st.markdown("""
<div style="background-color: #e8f4f8; padding: 1rem; border-radius: 10px; margin-bottom: 1rem; color: #333;">
    <h5 style="color: #2c5aa0; margin-bottom: 0.5rem;">📝 SQL Query Implementation</h5>
    <p style="color: #555; margin: 0; font-size: 0.9rem;">The following SQL query demonstrates how to find drivers not assigned to any bus route:</p>
</div>
""", unsafe_allow_html=True)

# Display SQL Query
sql_query = """
SELECT d.DriverID, d.Name
FROM Drivers d
LEFT JOIN BusRoutes br ON d.DriverID = br.AssignedDriverID
WHERE br.AssignedDriverID IS NULL;
"""

st.markdown("**Method 1: Using LEFT JOIN**")
st.code(sql_query, language="sql")

sql_query_2 = """
SELECT DriverID, Name
FROM Drivers
WHERE DriverID NOT IN (
    SELECT DISTINCT AssignedDriverID 
    FROM BusRoutes 
    WHERE AssignedDriverID IS NOT NULL
);
"""

st.markdown("**Method 2: Using NOT IN**")
st.code(sql_query_2, language="sql")

# Find Unassigned Drivers Button
if st.button("🔍 Find Unassigned Drivers", type="primary", use_container_width=True):
    unassigned_drivers = find_unassigned_drivers()
    
    st.subheader("📋 Query Results")
    
    if unassigned_drivers:
        result_df = pd.DataFrame(unassigned_drivers)
        st.success(f"Found {len(unassigned_drivers)} unassigned driver(s):")
        st.dataframe(result_df, use_container_width=True, hide_index=True)
        
        # Show detailed analysis
        st.markdown("### 📊 Analysis")
        total_drivers = len(st.session_state.drivers)
        assigned_drivers = total_drivers - len(unassigned_drivers)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Drivers", total_drivers)
        with col2:
            st.metric("Assigned Drivers", assigned_drivers)
        with col3:
            st.metric("Unassigned Drivers", len(unassigned_drivers))
        
    else:
        st.info("✅ All drivers are currently assigned to bus routes!")
        st.balloons()

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>📚 <strong>DBMS Case Study</strong> | Demonstrating SQL Queries for Driver-Route Management</p>
    <p>Built with Streamlit | Student: Abhineet (UID: 24bcs10039)</p>
</div>
""", unsafe_allow_html=True) 