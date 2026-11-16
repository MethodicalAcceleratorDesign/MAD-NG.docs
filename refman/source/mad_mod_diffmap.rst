.. index::
   Differential maps
   Taylor Series
   Truncated Power Series Algebra, TPSA

*****************
Differential Maps
*****************

This chapter describes real :type:`damap` and complex :type:`cdamap` objects as supported by MAD-NG. They are useful abstractions to represent non-linear parametric multivariate differential maps, i.e. `Diffeomorphisms <https://en.wikipedia.org/wiki/Diffeomorphism>`_, `Vector Fields <https://en.wikipedia.org/wiki/Vector_field>`_, `Exponential Maps <https://en.wikipedia.org/wiki/Exponential_map_(Lie_theory)>`_ and `Lie Derivative <https://en.wikipedia.org/wiki/Lie_algebra>`_.  The module for the differential maps is not exposed, only the contructors are visible from the :mod:`MAD` environment and thus, differential maps are handled directly by their methods or by the generic functions of the same name from the module :mod:`MAD.gmath`.

Introduction
============


Constructors
============

Functions
=========

Methods
=======

Operators
=========

Iterators
=========
damap
-----

Real and complex differential algebra maps.

.. code-block:: lua

    local m = damap { xy=o1, pt=o2, np=n, po=o3, vn=names, pn=names }
    local m = damap { nv=n, mo=o, np=n, po=o, no={...} }  -- as gtpsad
    local c = cdamap { ... }                              -- complex variant
    m.x, m.px, m.y, m.py, m.t, m.pt, m[i], m.knob         -- variables (GTPSA)
    local r = m1*m2, m^-1, m:eval(X), m:get1()            -- operations

The module damap provides the maps of GTPSA used by the commands to track the
derivatives of the orbit (e.g. one-turn maps, normalizing maps). A damap is
a list of GTPSA (one per variable, accessed by index or by name) sharing the
same descriptor, initialized to the identity, i.e. m.x = x0 + dx.

- The planes orders xy (default 1) and pt (default xy) build a 6D map with
  the variables x, px, y, py, t, pt (orders xy for x, px, y, py and pt for
  t, pt); np parameters (knobs) of order po (default 1) can be added, named
  by pn (default none) and accessible by name, e.g. m.k1. With mo, vo or no,
  the arguments are those of gtpsad (nv variables, default names from
  cvname). vn renames the variables. When pn is supplied, vn must contain
  one name per variable; defaults cover nv <= 6. For nv > 6, supply the
  complete vn list before naming the parameters.
- The commands set m.status: 'Xset' (built from coordinates), 'Mset' (from
  a damap), 'Aset' (normalizing map from a beta0 block or a normal form).
  track tracks damaps when mapdef is set or X0 contains damaps.

The methods are described in the subtopics methods (orders, orbit, linear
part, map operations, conversions, I/O, operators) and lie (Lie
operators).

.. rubric:: Return values

The constructors damap and cdamap, and cvname (names of the canonical
variables). The module extends typeid with is_damap, is_cdamap, isa_damap.

.. rubric:: Raised errors

The constructors trigger an error for invalid arguments, the operations for
incompatible maps (different descriptors or lengths).

.. rubric:: Examples

.. code-block:: lua

    local damap in MAD
    local m = damap { xy=2 }             -- 6D identity map at order 2
    m.x  = m.x + 0.5*m.px                -- drift-like linear part
    m.px = m.px - 0.1*m.x^2              -- thin sextupole-like kick
    local id = m*m:inv()                 -- composition: identity to order 2
    print(id.x:get'1', id.x:get'2')      -- coefficients of x (1) and x^2 (0)
    print(m:get1():get(1,2), m:nv())     -- 0.5 6 (matrix of the linear part)
    local v = m:eval{1e-3, 0, 0, 0, 0, 0}
    print(v[1], v[2])                    -- 0.001 -1e-07
    print((m^2).x:get'01')               -- 1 (0.5 + 0.5)
    local p = damap { xy=1, np=1, pn={'k1'} } -- 6 variables, 1 knob named k1
    print(#p, p:np(), p.k1:get'0000001') -- 6 1 1

damap lie
~~~~~~~~~

Lie operators of the damaps.

- Lie operators: exppb(f [,r\_]) (r = exp(:f:) m, f a damap of vector field
  or a tpsa Hamiltonian), logpb([m0] [,r\_]) (vector field of the map),
  lieexppb(fs [,r\_ [,inv]]) (product of the exponentials of the list fs),
  factor_map([dir]) (factorization m = l exp(f.grad) or exp(f.grad) l),
  vec2fld(f [,s] [,r\_]) and fld2vec([f] [,s]) (vector field <-> generating
  function).
- liebra(g [,r\_]) returns the Lie bracket <f,g> of the vector fields f (the
  damap itself) and g, as used by logpb.
- bchpb(g [,n] [,r\_]) returns the Baker-Campbell-Hausdorff combination of the
  vector fields f and g with at most n nested brackets (default 3), i.e.
  f + g + 1/2 <f,g> + 1/12 (<f,<f,g>> - <g,<f,g>>) - 1/24 <g,<f,<f,g>>>,
  equal to (I:exppb(g)*I:exppb(f)):logpb() up to the degree n+1 in (f, g).
- For both, r\_ = 'in' computes in place, and the damaps must share the
  descriptor and the length. The operator -m (method unm) negates the damap.

A vector-field argument gives the derivatives of the coordinates with
respect to the integration variable. A Hamiltonian argument is converted
internally: id:exppb(H) equals id:exppb(-id:vec2fld(H)). Parameters are
held fixed. The field, the input map and the result share a descriptor.

A Hamiltonian needs one more polynomial degree than its vector field.
Keep that degree in the descriptor before taking its derivatives.
If a nonlinear field has a nonzero constant component, truncating the
intermediate Lie brackets can change even low-order coefficients: higher
degrees can feed lower ones. Small final series terms alone do not check
this truncation error. Recenter the supplied field with translate(a) at
the incoming orbit a, retain guard orders, and check convergence as the
working order is increased. The number of guard orders is not universal.
translate(a) evaluates the old polynomial at a+deviation, so the shift
uses +a; its accuracy depends on the supplied polynomial's valid domain.

.. rubric:: Examples

.. code-block:: lua

    local damap in MAD
    local printf in MAD.utility
    local id = damap { nv=6, mo=3 }
    local H = .1*(id.x^3-3*id.x*id.y^2)/6
    local kick = id:exppb(H)
    local z = kick:eval{1e-3,0,0,0,0,0}
    printf("%.6e %.6e\n", z[1], z[2]) -- 1.000000e-03 -5.000000e-08
    local field = -id:vec2fld(H)
    print(kick:eq(id:exppb(field))) -- true

damap methods
~~~~~~~~~~~~~

Methods of the damaps.

Methods (r\_ is an optional result damap, 'in' for in place):

- Sizes and orders: nv(), np(), maxord(), maxlen(), ordlen(o), mord(),
  getord(o), cutord(o), clrord(o) (see tpsa). trunc([o]) changes the
  working orders of the variable components and returns their previous
  orders as a list. o is one order or a list by component; omitted orders
  restore each component's allocated limit. Parameters are unchanged.
- Constructors: same(), copy([r\_]), real(), imag(), cplx(re, im).
- Orbit and linear part: get0([v]) returns the vector of the constant
  terms (the orbit), set0(v [,a]) sets them (number or list), clr0() keeps
  the orbit, sets the linear part to the identity and clears the higher
  orders, get1([m]) returns the matrix of the linear part (rows: variables,
  columns: derivatives), set1(m) sets it, getm(tbl [,m]) returns the
  matrix of the coefficients of the monomials tbl, setvar(v) sets the
  identity map around the point v, eye([e]) sets e\*identity (default 1),
  clear().
- Map operations: compose(m2 [,r\_]) or m1\*m2 (composition m1(m2)), inv([r\_])
  or m^-1 (inverse), pinv(sel [,r\_]) (partial inverse on the variables
  selected by sel, a list of booleans), m^n (power), translate(v [,r\_]) (map
  expanded around v, i.e. m composed with v+identity), eval(v [,r\_]) (value
  of the map at the deviations v).
- Conversions: convert(r [,tbl [,pb]]) (copy to another descriptor with the
  variables mapped by tbl and pb the sign of the swapped pairs), toptc() and
  fromptc() (convert the longitudinal pair to/from the order and sign of
  PTC, preserving knobs). fromptc() extends maps with fewer than six
  coordinates to six coordinates.
- I/O: print([name] [,eps]), write(file [,name] [,eps]), damap:read(file),
  dif(m2 [,r\_] [,sum]) (relative difference, sum prints the summary).
- Operators: -m, m+n, m-n, m\*n (composition, also with numbers and GTPSA:
  term by term), m/n (composition with the inverse), m^n (power, -1
  inverse), m==n (with tolerance in eq(m, n, tol)).

