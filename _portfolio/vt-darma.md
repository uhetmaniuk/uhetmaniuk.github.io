---
title: "vt — virtual transport (DARMA)"
order: 7
role: "Minor contributor · DARMA-tasking"
summary: "C++ active-messaging runtime built on MPI: location-independent virtual objects that can migrate between ranks, enabling automatic dynamic load balancing."
tech: [C++, MPI, Load balancing]
repo: "https://github.com/DARMA-tasking/vt"
docs: "https://darma-tasking.github.io/docs/html/index.html"
---

[*vt*](https://github.com/DARMA-tasking/vt) is an open-source asynchronous runtime from the
DARMA-tasking project. It is an active messaging layer built directly on MPI: programs are
written in terms of virtual entities rather than ranks or threads, and *vt* manages their
location, so they can be migrated between processors. This makes automatic dynamic load
balancing possible with little change to the application.

**My role:** minor contributor to the examples and the documentation.

Documentation: [darma-tasking.github.io](https://darma-tasking.github.io/docs/html/index.html)
