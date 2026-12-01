# Case #01 — Official solution

Uvicorn listens only on the container's loopback interface. With the container on a bridge network, the published port targets its network interface, not its loopback interface. Evidence A shows the host-to-container mapping; Evidence D shows where the application is bound. Bind Uvicorn to `0.0.0.0` inside the container, rebuild and recreate it, and keep the host port bound to `127.0.0.1` if it only needs local access.

[Back to the case](README.md) · [Evidence](README.md#evidence)
