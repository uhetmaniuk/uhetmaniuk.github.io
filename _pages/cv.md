---
layout: archive
title: "CV"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

{% include base_path %}

Work experience
======
* 06/2019 - present: HPC/GPU Software Consultant, Shift Invert Ltd.
* 09/2014 - 06/2019: Associate Professor, [University of Washington](https://www.washington.edu)
  * Department of Applied Mathematics
* 06/2012 - 03/2017: Technical Consultant, [CMSoft, Inc](https://www.cmsoftinc.com)
* 09/2008 - 09/2014: Assistant Professor, [University of Washington](https://www.washington.edu)
  * Department of Applied Mathematics
* 11/2009 - 10/2010: Visiting Assistant Professor, [Stanford University](https://www.stanford.edu)
  * Department of Aeronautics & Astronautics
* 02/2003 - 08/2008: Limited-Term Employee, [Sandia National Laboratories](https://www.sandia.gov).

Education
======
* 1999-2002: Ph.D. in Aerospace Engineering Sciences, [University of Colorado](https://www.cu.edu).
* 1998-1999: D.E.A. in Numerical Analysis, Université of Paris VI.
* 1996-1999: Diploma of Engineering, Ecole Nationale des Ponts et Chaussées.
* 1993-1996: Diploma of Engineering, [Ecole Polytechnique](https://www.polytechnique.edu).

Skills
======
* Languages: C, C++, Fortran, MATLAB
* Parallel & GPU: CUDA, cuBLAS, cuSPARSE, cuSolver, CUB, cuGraph,
                            Kokkos, MPI, OpenMP
* Vectorization: AVX, AVX2 (SIMD)
* Tools: Git, Hg

Publications
======
  <ul>{% for post in site.publications reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
    
Teaching
======
  <ul>{% for post in site.teaching reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
  
