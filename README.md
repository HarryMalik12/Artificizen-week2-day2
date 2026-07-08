# FastAPI Learning Journey - Day 2

## Overview

Today I learned Pydantic models, request validation, response models,
nested models, custom validators, and response schemas in FastAPI.

## Tasks Completed

1.  UserCreate request model with POST endpoint.
2.  Field() constraints (email regex, age limits).
3.  UserCreate/UserRead with response_model and auto-increment id.
4.  Nested Address model inside UserCreate.
5.  Custom validation using @field_validator and @classmethod.
6.  ItemCreate/ItemRead with server-generated created_at timestamp.

## Key Concepts

-   BaseModel
-   Field()
-   response_model
-   Create vs Read schemas
-   Nested models
-   field_validator
-   classmethod
-   datetime.now()
-   JSON request/response
-   422 validation errors

## Commands

Start server:

``` powershell
python -m uvicorn filename:app --reload
```

Custom port:

``` powershell
python -m uvicorn filename:app --reload --port 8002
```

Swagger:

    http://127.0.0.1:8000/docs

## Learning Outcome

-   Build POST APIs
-   Validate request bodies
-   Create reusable schemas
-   Control API responses
-   Add custom validation
-   Generate server-side fields like id and created_at

**Author:** Haris Malik
