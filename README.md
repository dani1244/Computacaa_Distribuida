[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/fyG0yVON)
# How to execute

Run the server in your host (not inside any container)

$ python3 main.py

Launch containers with 1 worker each (this is your code)

When you successfully guess the password, the worker will receive an image file.

# Using Docker

## Build your docker container

$ docker build --tag projecto_final .

## Launching containers

$ docker run -d --name worker1 projecto_final

## Monitor your containers

$ docker ps -a

## Stop your container

$ docker stop <container id>

## Remove old containers

$ docker rm <container id>

# Tips for install in Ubuntu:

$ sudo apt-get install libsasl2-dev python-dev libldap2-dev libssl-dev python3-openssl
