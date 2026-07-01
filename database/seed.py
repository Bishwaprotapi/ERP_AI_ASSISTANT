"""
Seed the database with initial ERP menu data
"""
from database.db import db
import json

def seed_erp_menus():
    """Seed ERP menu items"""
    menus = [
        {
            'menu_name': 'Dashboard',
            'menu_path': '/dashboard',
            'module': 'Home',
            'description': 'Main dashboard with overview and statistics',
            'parent_id': None,
            'keywords': 'home, overview, statistics, main'
        },
        {
            'menu_name': 'Procurement',
            'menu_path': '/procurement',
            'module': 'Procurement',
            'description': 'Procurement management module',
            'parent_id': None,
            'keywords': 'purchase, buying, vendor, supplier'
        },
        {
            'menu_name': 'Purchase Orders',
            'menu_path': '/procurement/purchase-orders',
            'module': 'Procurement',
            'description': 'Manage purchase orders',
            'parent_id': None,
            'keywords': 'po, purchase order, buying order'
        },
        {
            'menu_name': 'Vendor Management',
            'menu_path': '/procurement/vendors',
            'module': 'Procurement',
            'description': 'Manage vendor information',
            'parent_id': None,
            'keywords': 'supplier, vendor management'
        },
        {
            'menu_name': 'Human Resources',
            'menu_path': '/hr',
            'module': 'HR',
            'description': 'Human resources management',
            'parent_id': None,
            'keywords': 'hr, human resources, employee, staff'
        },
        {
            'menu_name': 'Employee Management',
            'menu_path': '/hr/employees',
            'module': 'HR',
            'description': 'Manage employee records',
            'parent_id': None,
            'keywords': 'employee, staff, personnel'
        },
        {
            'menu_name': 'Payroll',
            'menu_path': '/hr/payroll',
            'module': 'HR',
            'description': 'Payroll management',
            'parent_id': None,
            'keywords': 'salary, payroll, payment, wages'
        },
        {
            'menu_name': 'Finance',
            'menu_path': '/finance',
            'module': 'Finance',
            'description': 'Finance and accounting module',
            'parent_id': None,
            'keywords': 'accounting, finance, money, accounts'
        },
        {
            'menu_name': 'Accounts Payable',
            'menu_path': '/finance/accounts-payable',
            'module': 'Finance',
            'description': 'Manage accounts payable',
            'parent_id': None,
            'keywords': 'ap, accounts payable, bills, payments'
        },
        {
            'menu_name': 'Accounts Receivable',
            'menu_path': '/finance/accounts-receivable',
            'module': 'Finance',
            'description': 'Manage accounts receivable',
            'parent_id': None,
            'keywords': 'ar, accounts receivable, invoices, collections'
        },
        {
            'menu_name': 'Inventory',
            'menu_path': '/inventory',
            'module': 'Inventory',
            'description': 'Inventory management',
            'parent_id': None,
            'keywords': 'stock, inventory, warehouse, items'
        },
        {
            'menu_name': 'Stock Management',
            'menu_path': '/inventory/stock',
            'module': 'Inventory',
            'description': 'Manage stock levels',
            'parent_id': None,
            'keywords': 'stock, items, products, goods'
        },
        {
            'menu_name': 'Sales',
            'menu_path': '/sales',
            'module': 'Sales',
            'description': 'Sales management',
            'parent_id': None,
            'keywords': 'sales, orders, customers, revenue'
        },
        {
            'menu_name': 'Sales Orders',
            'menu_path': '/sales/orders',
            'module': 'Sales',
            'description': 'Manage sales orders',
            'parent_id': None,
            'keywords': 'so, sales order, customer order'
        },
        {
            'menu_name': 'Logistics',
            'menu_path': '/logistics',
            'module': 'Logistics',
            'description': 'Logistics management',
            'parent_id': None,
            'keywords': 'logistics, shipping, transport, delivery'
        },
        {
            'menu_name': 'Shipping',
            'menu_path': '/logistics/shipping',
            'module': 'Logistics',
            'description': 'Shipping management',
            'parent_id': None,
            'keywords': 'shipping, delivery, courier'
        },
        {
            'menu_name': 'Manufacturing',
            'menu_path': '/manufacturing',
            'module': 'Manufacturing',
            'description': 'Manufacturing and production',
            'parent_id': None,
            'keywords': 'production, manufacturing, factory'
        },
        {
            'menu_name': 'Production',
            'menu_path': '/manufacturing/production',
            'module': 'Manufacturing',
            'description': 'Production planning and control',
            'parent_id': None,
            'keywords': 'production, manufacturing, assembly'
        }
    ]
    
    for menu in menus:
        query = """
            INSERT INTO erp_menus (menu_name, menu_path, module, description, parent_id, keywords)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        db.execute_query(query, (
            menu['menu_name'],
            menu['menu_path'],
            menu['module'],
            menu['description'],
            menu['parent_id'],
            menu['keywords']
        ))
    
    print(f"Seeded {len(menus)} ERP menu items")

if __name__ == '__main__':
    seed_erp_menus()
