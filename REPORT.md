# CXX GrooveGalaxy / BombAppetit / BlingBank / MediTrack Project Report

## 1. Introduction

(_Provide a brief overview of your project, including the business scenario and the main components: secure documents, infrastructure, and security challenge._)

(_Include a structural diagram, in UML or other standard notation._)

## 2. Project Development

### 2.1. Secure Document Format

#### 2.1.1. Design

(_Outline the design of your custom cryptographic library and the rationale behind your design choices, focusing on how it addresses the specific needs of your chosen business scenario._)

(_Include a complete example of your data format, with the designed protections._)

To implement this project we decided to use Python. Despite considering using Java, we opted for Python since we were already familiar with this language when working with Flask and web servers and databases.

An example of our protected data format is this document in json format.
The meal Voucher is protected by the belonging user's Public Key to make sure that only the user has access to it.
The Signature is created by the restaurant Private Key to prove it's integrity.

```plaintext
{
    "restaurantInfo": {
        "owner": "Jane Doe",
        "restaurant": "Burger King",
        "address": "456 Oak Street, Downtown",
        "genre": [
            "American",
            "Fast Food"
        ],
        "menu": [
            {
                "itemName": "Whopper",
                "category": "Burger",
                "description": "Flame-grilled beef patty topped with lettuce, tomato, onion, and mayo.",
                "price": 5.99,
                "currency": "USD"
            },
            {
                "itemName": "Chicken Fries",
                "category": "Chicken",
                "description": "Crispy chicken strips seasoned to perfection.",
                "price": 3.99,
                "currency": "USD"
            },
            {
                "itemName": "Vegetarian Wrap",
                "category": "Vegetarian",
                "description": "Grilled veggies wrapped in a soft tortilla with special sauce.",
                "price": 4.99,
                "currency": "USD"
            }
        ],
        "mealVoucher": "9ae5445606b9ff3a7d59ba1de0f3c65ad607b47da4c6ac4aea74be55248c0c1aac99326f31d53f0f442139e165bf88dd0d2871"
    },
    "signature": "jOIRj7OEML3utF6Ycuxy0QiKVN+Mb2md5hcju7zQONHXQKm+bH308xEkIzSxzrM7C84VpxZq9KGyFfw=="
}
```

#### 2.1.2. Implementation

(_Detail the implementation process, including the programming language and cryptographic libraries used._)

(_Include challenges faced and how they were overcome._)

### 2.2. Infrastructure

#### 2.2.1. Network and Machine Setup

(_Provide a brief description of the built infrastructure._)

(_Justify the choice of technologies for each server._)

#### 2.2.2. Server Communication Security

(_Discuss how server communications were secured, including the secure channel solutions implemented and any challenges encountered._)

(_Explain what keys exist at the start and how are they distributed?_)

### 2.3. Security Challenge

#### 2.3.1. Challenge Overview

(_Describe the new requirements introduced in the security challenge and how they impacted your original design._)

#### 2.3.2. Attacker Model

(_Define who is fully trusted, partially trusted, or untrusted._)

(_Define how powerful the attacker is, with capabilities and limitations, i.e., what can he do and what he cannot do_)

#### 2.3.3. Solution Design and Implementation

(_Explain how your team redesigned and extended the solution to meet the security challenge, including key distribution and other security measures._)

(_Identify communication entities and the messages they exchange with a UML sequence or collaboration diagram._)  

## 3. Conclusion

(_State the main achievements of your work._)

(_Describe which requirements were satisfied, partially satisfied, or not satisfied; with a brief justification for each one._)

(_Identify possible enhancements in the future._)

(_Offer a concluding statement, emphasizing the value of the project experience._)

## 4. Bibliography

(_Present bibliographic references, with clickable links. Always include at least the authors, title, "where published", and year._)

----
END OF REPORT
