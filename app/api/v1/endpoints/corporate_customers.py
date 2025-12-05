"""Corporate Customer Management Endpoints"""
from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas.corporate_customer import (
    CorporateCustomerCreate,
    CorporateCustomerUpdate,
    CorporateCustomerResponse
)
from app.services.customer import CorporateCustomerService

router = APIRouter(prefix="/corporate-customers", tags=["corporate-customers"])

# Service instance
corporate_customer_service = CorporateCustomerService()


@router.post(
    "/",
    response_model=dict,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new corporate customer",
    description="Creates a new corporate customer with the provided information"
)
async def create_corporate_customer(customer: CorporateCustomerCreate):
    """
    Create a new corporate customer.
    
    - **company_name**: Company name (required)
    - **tax_number**: Tax identification number (required, unique)
    - **email**: Corporate email address (required)
    - **phone**: Contact phone number
    - **address**: Company address
    - **city**: City
    - **country**: Country
    - **sector**: Business sector
    - **importance_level**: Customer importance level
    - **employee_count**: Number of employees
    - **annual_revenue**: Annual revenue
    - **contact_person**: Primary contact person name
    - **account_manager_id**: Assigned account manager ID
    """
    new_customer = corporate_customer_service.create_corporate_customer(customer)
    return {
        "success": True,
        "message": "Corporate customer created successfully",
        "data": new_customer
    }


@router.get(
    "/",
    response_model=dict,
    summary="Get all corporate customers",
    description="Returns a list of all corporate customers"
)
async def get_all_corporate_customers():
    """
    Get all corporate customers.
    """
    customers = corporate_customer_service.get_all_corporate_customers()
    return {
        "success": True,
        "data": customers
    }


@router.get(
    "/active",
    response_model=dict,
    summary="Get active corporate customers",
    description="Returns a list of active corporate customers only"
)
async def get_active_corporate_customers():
    """
    Get only active corporate customers.
    """
    customers = corporate_customer_service.get_active_corporate_customers()
    return {
        "success": True,
        "data": customers
    }


@router.get(
    "/tax-number/{tax_number}",
    response_model=dict,
    summary="Get corporate customer by tax number",
    description="Returns a corporate customer with the specified tax number"
)
async def get_corporate_customer_by_tax_number(tax_number: str):
    """
    Get a corporate customer by tax number.
    
    - **tax_number**: Tax identification number of the corporate customer
    """
    customer = corporate_customer_service.get_corporate_customer_by_tax_number(tax_number)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Corporate customer with tax number {tax_number} not found"
        )
    return {
        "success": True,
        "data": customer
    }


@router.get(
    "/{customer_id}",
    response_model=dict,
    summary="Get corporate customer by ID",
    description="Returns a specific corporate customer by ID"
)
async def get_corporate_customer(customer_id: int):
    """
    Get a specific corporate customer by ID.
    
    - **customer_id**: ID of the corporate customer to retrieve
    """
    customer = corporate_customer_service.get_corporate_customer_by_id(customer_id)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Corporate customer with ID {customer_id} not found"
        )
    return {
        "success": True,
        "data": customer
    }


@router.put(
    "/{customer_id}",
    response_model=dict,
    summary="Update corporate customer",
    description="Updates an existing corporate customer"
)
async def update_corporate_customer(customer_id: int, customer_update: CorporateCustomerUpdate):
    """
    Update a corporate customer.
    
    - **customer_id**: ID of the corporate customer to update
    - All fields are optional - only provided fields will be updated
    """
    updated_customer = corporate_customer_service.update_corporate_customer(customer_id, customer_update)
    if not updated_customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Corporate customer with ID {customer_id} not found"
        )
    return {
        "success": True,
        "message": "Corporate customer updated successfully",
        "data": updated_customer
    }


@router.delete(
    "/{customer_id}",
    response_model=dict,
    summary="Delete corporate customer",
    description="Deletes a corporate customer"
)
async def delete_corporate_customer(customer_id: int):
    """
    Delete a corporate customer.
    
    - **customer_id**: ID of the corporate customer to delete
    """
    success = corporate_customer_service.delete_corporate_customer(customer_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Corporate customer with ID {customer_id} not found"
        )
    return {
        "success": True,
        "message": "Corporate customer deleted successfully"
    }


@router.patch(
    "/{customer_id}/deactivate",
    response_model=dict,
    summary="Deactivate corporate customer",
    description="Sets a corporate customer as inactive (passive)"
)
async def deactivate_corporate_customer(customer_id: int):
    """
    Deactivate a corporate customer (set as passive).
    
    - **customer_id**: ID of the corporate customer to deactivate
    """
    updated_customer = corporate_customer_service.deactivate_corporate_customer(customer_id)
    if not updated_customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Corporate customer with ID {customer_id} not found"
        )
    return {
        "success": True,
        "message": "Corporate customer deactivated successfully",
        "data": updated_customer
    }


@router.patch(
    "/{customer_id}/activate",
    response_model=dict,
    summary="Activate corporate customer",
    description="Sets a corporate customer as active"
)
async def activate_corporate_customer(customer_id: int):
    """
    Activate a corporate customer.
    
    - **customer_id**: ID of the corporate customer to activate
    """
    updated_customer = corporate_customer_service.activate_corporate_customer(customer_id)
    if not updated_customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Corporate customer with ID {customer_id} not found"
        )
    return {
        "success": True,
        "message": "Corporate customer activated successfully",
        "data": updated_customer
    }
