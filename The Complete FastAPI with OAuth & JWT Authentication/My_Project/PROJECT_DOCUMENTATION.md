# Project Documentation - FastAPI with OAuth and JWT Authentication

This document explains the full workflow of the project, the folder structure, the database design, the request flow, and the authentication implementation in a clean and structured manner.

---

## 1. Project Overview

This project is a small FastAPI application that demonstrates:

- Building REST APIs with FastAPI
- Creating database models using SQLAlchemy
- Managing products and sellers
- Hashing passwords with bcrypt
- Implementing user authentication using JWT tokens

The application is designed as a learning project for building secure FastAPI APIs with authentication.

---

## 2. Tech Stack

The project uses the following tools and libraries:

- FastAPI for API development
- Uvicorn as the ASGI server
- SQLAlchemy for database handling
- SQLite as the local database
- Pydantic for request and response validation
- Passlib with bcrypt for password hashing
- python-jose for JWT token generation and verification
- python-multipart for form-based login support

---

## 3. Project Structure

The main folders and files are organized like this:

- [main.py](main.py) - application entry point
- [requirements.txt](requirements.txt) - project dependencies
- [product](product) - main application package
  - [product/database.py](product/database.py) - SQLAlchemy setup and database session
  - [product/models.py](product/models.py) - database models
  - [product/schemas.py](product/schemas.py) - Pydantic schemas
  - [product/main.py](product/main.py) - FastAPI app registration
  - [product/routers](product/routers) - API endpoints
    - [product/routers/product.py](product/routers/product.py) - product CRUD endpoints
    - [product/routers/seller.py](product/routers/seller.py) - seller registration endpoint
    - [product/routers/login.py](product/routers/login.py) - login and JWT authentication logic

---

## 4. Application Flow Structure

The application works in the following way:

1. The FastAPI app starts from [product/main.py](product/main.py).
2. The app includes routers for products, sellers, and authentication.
3. SQLAlchemy creates the database tables automatically.
4. Incoming requests are routed to the relevant endpoint.
5. The endpoint interacts with the database using a session.
6. Data is validated using Pydantic schemas before being processed.

### High-level flow

```mermaid
flowchart TD
    A[Client sends request] --> B[FastAPI app]
    B --> C[Router handles request]
    C --> D[Database session]
    D --> E[SQLAlchemy model]
    E --> F[Response returned to client]
```

---

## 5. Database Design

The project uses two main database entities:

### Seller
A seller represents a user who can register and log in.

Fields:
- id
- username
- email
- password

### Product
A product belongs to a seller.

Fields:
- id
- name
- description
- price
- seller_id

### Relationship
A seller can have many products, and each product belongs to one seller.

```mermaid
erDiagram
    SELLER ||--o{ PRODUCT : owns
    SELLER {
        int id
        string username
        string email
        string password
    }
    PRODUCT {
        int id
        string name
        string description
        int price
        int seller_id
    }
```

---

## 6. Working Progress / Development Flow

This project was built in a step-by-step manner:

### Step 1: Application setup
- A FastAPI application was created.
- Routers were registered to separate responsibilities.

### Step 2: Database connection setup
- SQLAlchemy engine and session were configured.
- SQLite database file was connected.

### Step 3: Models and schemas
- Database models were defined for sellers and products.
- Pydantic schemas were created to validate request and response data.

### Step 4: Product module
- CRUD operations were created for products.
- Product data could be read, created, updated, and deleted.

### Step 5: Seller registration
- A seller registration endpoint was added.
- Passwords were securely hashed before saving.

### Step 6: Authentication implementation
- A login endpoint was created.
- Username and password were verified.
- A JWT access token was generated on successful login.
- The token was later used to authorize protected routes.

---

## 7. Request and Response Flow

### Product flow

```mermaid
flowchart LR
    A[Client requests product list] --> B[FastAPI route]
    B --> C[Read data from database]
    C --> D[Return product data]
```

### Seller registration flow

```mermaid
flowchart LR
    A[Client sends seller data] --> B[FastAPI route]
    B --> C[Hash password]
    C --> D[Save seller in database]
    D --> E[Return registered seller data]
```

### Product creation flow

```mermaid
flowchart LR
    A[Client sends product data] --> B[FastAPI route]
    B --> C[Create new product object]
    C --> D[Save to database]
    D --> E[Return confirmation]
```

---

## 8. Authentication Section

Authentication is implemented separately and is one of the most important parts of this project.

### Purpose of authentication
Authentication ensures that only registered and verified users can access protected parts of the API.

In this project:
- A seller registers with a username, email, and password.
- The password is stored as a hashed value.
- A seller can log in with their username and password.
- If credentials are correct, the server issues a JWT token.
- That token is used for future protected requests.

---

## 9. Authentication Flow

### Step-by-step flow

1. The user sends login data through the login endpoint.
2. The system checks whether the username exists in the database.
3. The password is verified using bcrypt.
4. If verification succeeds, a JWT token is generated.
5. The token is returned to the client.
6. The client sends the token in the Authorization header for protected routes.
7. The server decodes and validates the token.
8. If the token is valid, access is granted.

### Authentication flow diagram

```mermaid
flowchart TD
    A[User enters username and password] --> B[Login endpoint]
    B --> C[Check username in database]
    C --> D{User found?}
    D -- No --> E[Return error]
    D -- Yes --> F[Verify password]
    F --> G{Password correct?}
    G -- No --> H[Return invalid password error]
    G -- Yes --> I[Generate JWT token]
    I --> J[Return access token to client]
    J --> K[Client sends token for protected routes]
    K --> L[Validate token]
    L --> M[Allow or deny access]
```

---

## 10. Login and Token Generation

The login logic is implemented in [product/routers/login.py](product/routers/login.py).

### What happens during login

- The endpoint receives username and password from the request form.
- It searches for the seller in the database by username.
- If the seller does not exist, an error is returned.
- If the password is wrong, an error is returned.
- If everything is correct, a JWT access token is created.

### Token details

- Token type: bearer
- Secret key: hardcoded in the learning project
- Algorithm: HS256
- Expiration time: 20 minutes

This means that once a token is issued, it remains valid for a limited time before it expires.

---

## 11. Protected Route Handling

The authentication system is used for protected routes through dependency injection.

### How it works

- The client sends a token in the Authorization header.
- FastAPI reads the token.
- The token is decoded using the secret key.
- The username inside the token is extracted.
- The system identifies the current user from the token data.

This helps protect routes so that only authenticated users can access them.

---

## 12. Important Implementation Notes

The current project is a beginner-friendly implementation and includes the following points:

- Passwords are hashed before being stored.
- JWT is used for stateless authentication.
- Authentication is based on username and password.
- The project uses SQLite, which is simple and suitable for learning.
- The implementation is educational and not yet a production-grade security setup.

### Current practical observations

- Seller registration works and stores a hashed password.
- Login returns a JWT token on success.
- Product routes are implemented for CRUD operations.
- Some routes are protected while others are still open depending on the current implementation.

---

## 13. How the Project Works End to End

A complete user journey can be described like this:

1. A seller registers an account.
2. The password is hashed and saved.
3. The seller logs in.
4. A JWT token is returned.
5. The token is used to access protected API routes.
6. Products can be managed through the product router.
7. Data is stored in the SQLite database.

```mermaid
flowchart TD
    A[Register seller] --> B[Hash password]
    B --> C[Save seller in DB]
    C --> D[Login with credentials]
    D --> E[Generate JWT token]
    E --> F[Use token for protected access]
    F --> G[Manage products]
    G --> H[Store and retrieve data from DB]
```

---

## 14. Summary

This project demonstrates a complete beginner-friendly FastAPI application with:

- API routing
- Database modeling
- CRUD functionality
- Password hashing
- JWT-based authentication
- Protected route access

It is a strong example of how a simple authentication system can be built using FastAPI.

---

## 15. Suggested Learning Path

If you want to deepen this project further, the next improvements could be:

- Add role-based access control
- Add user profile endpoints
- Use refresh tokens
- Improve error handling and response messages
- Protect all product routes consistently
- Move to a production database such as PostgreSQL

---

This documentation is intended to give a clear understanding of the implementation and the flow of the project without changing the code.
