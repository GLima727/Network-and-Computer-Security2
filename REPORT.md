# C18 BombAppetit Project Report
## 1. Introduction

(_Provide a brief overview of your project, including the business scenario and the main components: secure documents, infrastructure, and security challenge._)

BombAppetit is a system where Users can explore a variety of restaurants and manage the vouchers that they own for each one respectively. They should be able to use or transfer their vouchers to another User of their choosing.

These vouchers will be stored in secure documents, that prevents other User's from accessing a voucher that doesn't belong to them.
The documents will also have the menu for the restaurant protected in a way that allows Users to be certain that it hasn't been tampered with.

Each user can also write a review for a restaurant and read other User's reviews and all reviews are authenticated by the User that wrote them.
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

We used the `cryptography` library in python to make the algorithms that encrypt, decrypt and verify the documents. These files lie in src/security_library/algos.py. Since the code provided by the teachers of the class was written in Java we couldn't base our work on what we had done in the practical lectures, however, python was not very hard to deal with.

For the API we used Flask with SQLAlchemy to connect to the PostgreSQL Database we used. We used this libraries and frameworks because we were confortable with them.
One challenge faced was enabling https in Flask, as we needed a certification file and a key file. 

For the client we used a library that we weren't familiar but quickly got, `PyInquirer` library, this allows to build easy interactive command line interfaces. For the client to connect to the API itself we used the `requests` library.

For the database using Postgres was quite the challenge since we had to configure a lot of files to make the ips of every VM work, but after this was all done everything worked quite smoothly.




### 2.2. Infrastructure

#### 2.2.1. Network and Machine Setup

(_Provide a brief description of the built infrastructure._)

(_Justify the choice of technologies for each server._)

Our built infrastructure consists of 4 Virtual machines.
The VM that runs the Database server is only connected to the Firewall and Gateway VM for improved security, and this FW&GW VM will then connect to the API VM that runs the flask app to make the link to the database.
Finally the Client VM will only be connected to the API VM that runs the application.

We opted for postgres for our database considering it is one of the most popular options for database management systems, and also for the fact that we were familiar with this technology.

For our application, Flask seemed like the only choice due to it's simplicity and flexibility for developing web applications, and even though we didn't develop a web app for this project, doing so would not be too much of a challenge with Flask.

For our CLI, we used the library PyInquirer considering Python was the language we were most confortable with, and it would integrate nicely with our Python application. This way we could avoid mixing different languages in our project.

#### 2.2.2. Server Communication Security

(_Discuss how server communications were secured, including the secure channel solutions implemented and any challenges encountered._)

(_Explain what keys exist at the start and how are they distributed?_)

The communication between the Database Server and the Flask application has the following security measures:
- A layer of security in the form of a Firewall and Gateway Virtual Machine that acts as a middle man to prevent the API VM and the DB VM to communicate directly.
- The Firewall makes sure to block any communication to the Database that is not from the FW&GW VM IP address.
- The API VM will also not allow any https requests that are not destined for the port that the application is running. 
- The flask app will also run on https so both the application and the database have TLS protection when communicating making all packets encrypted.

### 2.3. Security Challenge

#### 2.3.1. Challenge Overview

(_Describe the new requirements introduced in the security challenge and how they impacted your original design._)
With the security challenge our project was introduced to reviews written by Users. These reviews can be read by any User and they must be able to verify it's authenticity.

The vouchers would now be tied to specific Users, with the option of being used or transfered to another User. 

Since each user still only has its own keys, some dynamic key distribution had to be implemented.

#### 2.3.2. Attacker Model

(_Define who is fully trusted, partially trusted, or untrusted._)

(_Define how powerful the attacker is, with capabilities and limitations, i.e., what can he do and what he cannot do_)

An attacker using Spoofing could not fullfil his attack considering every communication packet is protected and encrypted by TLS.

#### 2.3.3. Solution Design and Implementation

(_Explain how your team redesigned and extended the solution to meet the security challenge, including key distribution and other security measures._)

(_Identify communication entities and the messages they exchange with a UML sequence or collaboration diagram._)  

## 3. Conclusion

(_State the main achievements of your work._)
Our project managed to create a fully functioning connection between a Database Server and a Flask application with high levels of security including https, firewall and Gateway.

(_Describe which requirements were satisfied, partially satisfied, or not satisfied; with a brief justification for each one._)

We managed to ensure Integrity of every Restaurant document with a Signature generated with the Restaurant's `Private key`.
The vouchers were sucessfully protected with the belonging User's `Public key` to ensure that only they can use it or transfer it.
The transfer was sucessfull by ###

(_Identify possible enhancements in the future._)

For improvements we could provide 
(_Offer a concluding statement, emphasizing the value of the project experience._)

This project, despite the many difficultys, showed itself to be very rewarding and valuable.
For the first time we found ourselves working with databases, networks, security and web applications, all for the same project, which made us strategize and grow as both students and programmers.

## 4. Bibliography

(_Present bibliographic references, with clickable links. Always include at least the authors, title, "where published", and year._)

----
END OF REPORT
