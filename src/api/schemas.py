"""Pydantic request and response models for the API."""

from typing import Literal

from pydantic import BaseModel, Field


class UserIdResponse(BaseModel):
    """API response containing a user identifier."""

    error: bool = Field(..., description="Indicates if there was an error")
    message: str = Field(..., description="Message describing the result")
    user_id: int = Field(..., description="ID of the user")


class PortfolioIdResponse(BaseModel):
    """API response containing a portfolio identifier."""

    error: bool = Field(..., description="Indicates if there was an error")
    message: str = Field(..., description="Message describing the result")
    portfolio_id: int = Field(..., description="ID of the portfolio")

