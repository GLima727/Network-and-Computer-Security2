# T18 BombAppetit Read Me

<!-- this is an instruction line; after you follow the instruction, delete the corresponding line. Do the same for all instruction lines! -->

## Team

| Number | Name              | User                             | E-mail                                                |
| -------|-------------------|----------------------------------| ------------------------------------------------------|
| 99102  |   Manuel Albino   | <https://github.com/bin0o>       | <mailto:manuel.albino@tecnico.ulisboa.pt>             |
| 99077  |  Guilherme Lima   | <https://github.com/GLima727>    | <mailto:guilhermegutierrez727@tecnico.ulisboa.pt>     |
| 99125  |   Tiago Caldas    | <https://github.com/caldas479>   | <mailto:tiago.rodrigues.caldas@tecnico.ulisboa.pt>    |

![Alice](img/ManuelAlbino.png) ![Bob](img/GuilhermeLima.png) ![Charlie](img/TiagoCaldas.png)

## Contents

This repository contains documentation and source code for the *Network and Computer Security (SIRS)* project.

The [REPORT](REPORT.md) document provides a detailed overview of the key technical decisions and various components of the implemented project.
It offers insights into the rationale behind these choices, the project's architecture, and the impact of these decisions on the overall functionality and performance of the system.

This document presents installation and demonstration instructions.

## Installation

To see the project in action, it is necessary to setup a virtual environment, with N networks and M machines.  

The following diagram shows the networks and machines:

*(include a text-based or an image-based diagram)*

VM CLIENT 1 <-----> VM API ------> VM DB

### Prerequisites

All the virtual machines are based on: Linux 64-bit, Kali 2023.3  

[Download](https://www.virtualbox.org/wiki/Downloads) and [install](https://www.kali.org/docs/virtualization/install-virtualbox-guest-vm/) a virtual machine of Kali Linux 2023.3.  
Clone the base machine to create the other machines.

### Machine configurations

For each machine, there is an initialization script with the machine name, with prefix `init-` and suffix `.sh`, that installs all the necessary packages and makes all required configurations in the a clean machine.

Inside each machine, use Git to obtain a copy of all the scripts and code.

```sh
$ git clone https://github.com/tecnico-sec/t18-tiago-manuel-guilherme
```

Next we have custom instructions for each machine.

#### Machine 1

This machine runs the Server API

*(describe what kind of software runs on this machine, e.g. a database server (PostgreSQL 16.1))*

This machine will be running Flask 3.0.0.
To verify:

```sh
$ setup command
$ sudo ifconfig eth0 192.168.0.10/24 up
$ openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365
```

To test:

```sh
$ test command
$ sudo src
$ flask run --cert=ssl/cert.pem --key=ssl/key.pem
 
```

The expected results are a flask app running in your local host,
to specify you can change the host or the port to your liking.
```sh
$ flask run -h host -p port
 
```
If you receive the following message ... then ...

*(explain how to fix some known problem)*

#### Machine 2

This machine runs the Database Server

This machine will be running a database server (PostgreSQL 16).
To verify:

```sh
$ setup command
$ sudo ifconfig eth0 192.168.0.100/24 up
root㉿kali)-[~]
└─# sudo -u postgres psql -d bombappetit


```

To test:

```sh
$ cd src 
$ python3 clear_db.py
$ python3 init_db.py
 
```

The expected results are a postgres database running in your terminal.

#### Machine 3

This machine runs the Client 

This machine will be running Python3.

To verify:

```sh
$ setup command
$ sudo ifconfig eth0 192.168.0.200/24 up
```

To test:

```sh
$ cd src 
$ python3 cli.py
```

The expected result is a CLI asking for a Username.


## Demonstration

Now that all the networks and machines are up and running, ...

*(give a tour of the best features of the application; add screenshots when relevant)*

```sh
$ demo command
```

*(replace with actual commands)*

*(IMPORTANT: show evidence of the security mechanisms in action; show message payloads, print relevant messages, perform simulated attacks to show the defenses in action, etc.)*

This concludes the demonstration.

## Additional Information

### Links to Used Tools and Libraries

- [Java 11.0.16.1](https://openjdk.java.net/)
- [Maven 3.9.5](https://maven.apache.org/)
- ...

### Versioning

We use [SemVer](http://semver.org/) for versioning.  

### License

This project is licensed under the MIT License - see the [LICENSE.txt](LICENSE.txt) for details.

----
END OF README
