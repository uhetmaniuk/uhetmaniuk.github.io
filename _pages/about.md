---
permalink: /
title: "Ulrich Hetmaniuk"
excerpt: "HPC software engineer and applied mathematician — sparse solvers, eigensolvers, and GPU numerical libraries."
author_profile: true
redirect_from:
  - /about/
  - /about.html
---

I design and build high-performance numerical libraries for large-scale scientific computing.
For more than 25 years my work has centered on sparse linear algebra: sparse symmetric
LDLᵀ/Cholesky factorization, algebraic multigrid, Krylov solvers, and eigensolvers, along
with finite element methods. Today much of it runs on GPUs (CUDA and the NVIDIA math libraries,
Kokkos), with MPI and OpenMP.

Since 2018 I have worked independently through **Shift-Invert Ltd.**, helping teams write
or speed up solver-heavy simulation codes. See the [Portfolio](/portfolio/) for projects.

Before that, I was a faculty member in the Department of Applied Mathematics at the University
of Washington (2008–2019), and earlier a researcher at Sandia National Laboratories, where I
co-authored the Anasazi eigensolver package in Trilinos. My research covers multiscale finite
element methods, acoustic scattering, domain decomposition, and reduced-order modeling
([publications](/publications/)).

Recent posts
------

<div markdown="0">
{%- assign recent = site.posts | slice: 0, 5 -%}
{%- if recent.size > 0 -%}
{%- for post in recent -%}
{% include archive-single.html %}
{%- endfor -%}
<p><a href="{{ '/year-archive/' | relative_url }}">All posts →</a></p>
{%- else -%}
<p>First posts coming soon.</p>
{%- endif -%}
</div>
