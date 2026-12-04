---
title: "SuperDex Physics — linear algebra in mochi_core"
order: 5
role: "Contributor · Project SuperDex (Meta)"
summary: "Linear algebra layer of the contact-first physics engine behind Project SuperDex, a platform for dexterous-manipulation research: sparse factorizations, Krylov solvers and preconditioners, on CPU and CUDA."
tech: [C++, CUDA, Sparse direct solvers, Krylov methods]
repo: "https://github.com/facebookresearch/project_superdex/tree/stable/superdex_physics/libraries/mochi/mochi_core/include/mochi_core/linear_algebra"
links:
  - label: "Project SuperDex"
    url: "https://projectsuperdex.com/"
---

[Project SuperDex](https://github.com/facebookresearch/project_superdex) is an open-source
platform published by Meta for dexterous-manipulation research. It combines a physics engine,
robotics tools, a reinforcement-learning interface and VR teleoperation. Its physics engine,
SuperDex Physics, is built on the `mochi_core` library.

I contributed to the **linear algebra component** of `mochi_core`, which provides:

- dense and block-sparse matrix types and kernels;
- direct solvers: dense LDLᵀ, LU and QR, and a multifrontal sparse factorization;
- Krylov solvers (PCG, GMRES, MINRES) with block Jacobi, SSOR, incomplete Cholesky and
  algebraic multigrid preconditioners;
- CUDA versions of the sparse matrices, PCG, GMRES and block Jacobi preconditioning.

Source: [`mochi_core/include/mochi_core/linear_algebra`](https://github.com/facebookresearch/project_superdex/tree/stable/superdex_physics/libraries/mochi/mochi_core/include/mochi_core/linear_algebra)
