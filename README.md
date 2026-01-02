🔗 TinyURL – URL Shortener (Django + System Design)

A production-style URL shortening service built using Django, PostgreSQL, Redis, and Docker.
The project focuses on scalable system design, using a cache-first architecture to handle high read traffic efficiently.

Short URLs are generated using Base62 encoding, stored in PostgreSQL for persistence, and cached in Redis to ensure low-latency redirects. The application is fully Dockerized and runs with Gunicorn, following real-world backend deployment practices.

Designed specifically for backend and system design interview preparation, this project demonstrates knowledge of caching strategies, database design, Docker-based infrastructure, and production-ready Django architecture.