# Launching the Server as a container:

```
$ docker pull diogogomes/cd2025
$ docker run -d --name server diogogomes/cd2025
```

Want to test a lenghtier password ?

```
$ docker run -d --name server -e PASSWORD_SIZE=2 diogogomes/cd2025
```

# Finding the address of the server:

```
$ docker logs server
