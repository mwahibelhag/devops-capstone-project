# User Stories - Customer Accounts Microservice

## Format
**As a** [role]  
**I need** [feature/capability]  
**So that** [business value/outcome]

---

## 1. Create an Account
**As a** Customer Service Representative  
**I need** to create a new customer account via the REST API  
**So that** new customers can be registered in the system

### Acceptance Criteria
- Given valid account details are provided
- When a `POST /accounts` request is sent
- Then the account is stored and a `201 Created` response is returned with the account data

---

## 2. Read an Account
**As a** Customer Service Representative  
**I need** to retrieve an existing customer account by ID  
**So that** I can view customer account details

### Acceptance Criteria
- Given an account with a valid ID exists
- When a `GET /accounts/{id}` request is sent
- Then a `200 OK` response is returned with the account details

---

## 3. Update an Account
**As a** Customer Service Representative  
**I need** to update an existing customer account's information  
**So that** account records stay accurate and up to date

### Acceptance Criteria
- Given an account with a valid ID exists
- When a `PUT /accounts/{id}` request with updated fields is sent
- Then the account is updated and a `200 OK` response is returned

---

## 4. Delete an Account
**As a** Customer Service Representative  
**I need** to delete an existing customer account by ID  
**So that** closed or duplicate accounts can be removed

### Acceptance Criteria
- Given an account exists
- When a `DELETE /accounts/{id}` request is sent
- Then the account is removed and a `204 No Content` response is returned

---

## 5. List All Accounts
**As a** Customer Service Representative  
**I need** to list all customer accounts  
**So that** I can browse or audit all registered accounts

### Acceptance Criteria
- Given accounts exist in the service
- When a `GET /accounts` request is sent
- Then a `200 OK` response is returned with a list of accounts
