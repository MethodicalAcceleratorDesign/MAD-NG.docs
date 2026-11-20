.. index::
   Differential algebraic maps
   Taylor Series
   Truncated Power Series Algebra, TPSA

***************************
Differential Algebraic Maps
***************************

This chapter describes real :type:`damap` and complex :type:`cdamap` objects as supported by MAD-NG. They are useful abstractions to represent non-linear parametric multivariate differential maps, i.e. `Diffeomorphisms <https://en.wikipedia.org/wiki/Diffeomorphism>`_, `Vector Fields <https://en.wikipedia.org/wiki/Vector_field>`_, `Exponential Maps <https://en.wikipedia.org/wiki/Exponential_map_(Lie_theory)>`_ and `Lie Derivative <https://en.wikipedia.org/wiki/Lie_algebra>`_.  The module for the differential maps is not exposed, only the constructors are visible from the :mod:`MAD` environment and thus, differential maps are handled directly by their methods.

Introduction
============

A differential algebraic map (damap) is a list of GTPSA, one per variable, sharing the same descriptor (see :doc:`Differential Algebra <mad_mod_diffalg>`), which represents the truncated Taylor expansion of a map :math:`\vec{z}_{\text{out}} = \mathcal{M}(\vec{z}_{\text{in}})` around a point, the orbit, possibly depending on parameters (knobs). The commands :doc:`track <mad_cmd_track>`, :doc:`cofind <mad_cmd_cofind>` and :doc:`twiss <mad_cmd_twiss>` track damaps through the elements to compute the one-turn maps, the normalizing maps and the optical functions at any order, see the attribute :literal:`mapdef` of :var:`track`. A new damap is the identity map, i.e. each variable is the sum of its value (the orbit, zero by default) and of its own first order monomial.

The 6D damaps have the canonical variables :literal:`x`, :literal:`px`, :literal:`y`, :literal:`py`, :literal:`t`, :literal:`pt` (see :doc:`Optics <mad_phy_optics>`), accessible by index or by name, e.g. :expr:`m[1]` or :expr:`m.x`, and the parameters follow the variables, e.g. :expr:`m[7]` or :expr:`m.k1` if named. The variables and the parameters are GTPSA of the descriptor of the map, the parameters being shared by the copies of the map.

Constructors
============

The constructors are directly available from the :mod:`MAD` environment.

.. function:: damap ({...})
              cdamap ({...})

   Return a real or complex damap set to the identity, specified either by the orders of the planes (6D maps):

   - :var:`xy` the order of the transverse variables :literal:`x`, :literal:`px`, :literal:`y`, :literal:`py` (default: :const:`1`);
   - :var:`pt` the order of the longitudinal variables :literal:`t`, :literal:`pt` (default: :var:`xy`);
   - :var:`np` the number of parameters (default: :const:`0`), of order :var:`po` (default: :const:`1` if :var:`np` :math:`>0`), with :var:`ko` the order of their cross terms (default: :const:`1`, none) and :var:`to` the total order (default: :var:`mo` + :var:`po`);

   or, if one of :var:`mo`, :var:`vo` or :var:`no` is given, by the arguments of :func:`gtpsad`, i.e. :var:`nv` variables of order :var:`mo` (or the orders :var:`no` per variable and parameter), with :var:`np` parameters of order :var:`po`. In both cases:

   - :var:`vn` renames the variables (default: the canonical names for :var:`nv` :math:`\leq 6`, see :func:`cvname`);
   - :var:`pn` names the parameters (default: none), which requires one name per variable in :var:`vn` when :var:`nv` :math:`>6`, and the names must be unique.

   The variables are allocated at the total order :var:`to` (:literal:`d.mo`), the parameters at their order. The orders :var:`no` limit the exponent of each variable and parameter in the monomials (e.g. :expr:`pt=1` keeps the terms linear in :literal:`pt`), so the coefficients of the allowed monomials are those of the map without these limits. The command :func:`track` expects :literal:`x`, :literal:`px`, :literal:`y`, :literal:`py` at the variables order :var:`mo`, and :literal:`t`, :literal:`pt` of order at most :var:`mo` when :literal:`pt` stays constant (5D) or exactly :var:`mo` when :literal:`pt` changes (6D: RF cavities, radiation); it warns otherwise. If the closed orbit depends on the parameters (e.g. orbit knobs), the map at the closed orbit is exact up to the total order :var:`mo` only: use :expr:`to=mo` with :var:`mo` the total order needed.

   Example: :expr:`damap{xy=2, pt=3}`, :expr:`damap{nv=4, mo=3}`, :expr:`damap{np=2, pn={'k1','k2'}}`.

Attributes
==========

.. constant:: damap.x, damap.px, damap.y, damap.py, damap.t, damap.pt

   The GTPSA of the variables, also accessible by index, e.g. :expr:`m[1]`, and the parameters by their index or their name. Assigning a number to a variable sets its value and keeps its first order monomial, i.e. :expr:`m.x = 1e-3` sets the orbit, while assigning a GTPSA copies it, e.g. :expr:`m.x = m.x + 0.5*m.px`. The length operator :expr:`#m` returns the number of variables.

.. constant:: damap.status

   A *string* set by the commands to record how the map was initialized: :literal:`"Xset"` (from coordinates), :literal:`"Mset"` (from a damap) or :literal:`"Aset"` (normalizing map from a :doc:`beta0 <mad_gen_beta0>` block or a normal form), see :var:`track`. Other fields can be attached to a damap, e.g. :literal:`beam`, :literal:`id` or :literal:`rfdf`.

Functions
=========

.. function:: is_damap (a)
              is_cdamap (a)
              isa_damap (a)

   Return :const:`true` if :var:`a` is respectively a real damap, a complex damap, or one of them, :const:`false` otherwise. These functions are available from the module :mod:`MAD.typeid`.

.. function:: cvname

   The read-only *list* of the default names of the variables for 1 to 6 variables, e.g. :expr:`cvname[6]` is :expr:`{'x','px','y','py','t','pt'}` with the indexes of the names, e.g. :expr:`cvname[6].pt == 6`.

Methods
=======

The optional argument :var:`r_` of the methods is the damap holding the result, or :literal:`'in'` to compute in place. The damaps involved in an operation must share the same descriptor and length.

Sizes and Orders
----------------

.. function:: damap:nv()
              damap:np()
              damap:maxord()
              damap:maxlen()
              damap:ordlen(o)

   Return the number of variables, the number of parameters, the maximum order, the maximum number of coefficients, and the number of coefficients up to the order :var:`o` of the components.

.. function:: damap:mord([hi])

   Return the highest working order of the variables components, or their highest current polynomial order if :var:`hi` is :const:`true`.

.. function:: damap:trunc([o])

   Set the working orders of the variables components to :var:`o` (one order or a *list* per component, omitted orders restore the allocated orders) and return their previous orders as a *list*. The parameters are unchanged.

.. function:: damap:getord(o [,r_])
              damap:cutord(o [,r_])
              damap:clrord(o [,r_])

   Apply the methods of the same names of GTPSA to each component, i.e. keep the order :var:`o`, cut the orders below or above :var:`o`, or clear the order :var:`o`, see :doc:`Differential Algebra <mad_mod_diffalg>`.

Cloning
-------

.. function:: damap:same([e])
              damap:copy([r_])

   Return a new damap of the same structure, sharing the parameters unless :var:`e` is :const:`true` (or a number or a complex for the type promotion), respectively a copy of the damap.

.. function:: damap:real([r_])
              damap:imag([r_])
              damap:cplx(re, im [,r_])

   Return the real part, the imaginary part of a complex damap, or the complex damap built from two real damaps.

Orbit and Linear Part
---------------------

.. function:: damap:get0([v])
              damap:set0(v [,a])

   Return the *vector* of the constant terms (the orbit), respectively set them from a number or a *list*.

.. function:: damap:clr0()

   Keep the orbit, set the linear part to the identity and clear the higher orders.

.. function:: damap:get1([m])
              damap:set1(m)

   Return the *matrix* of the linear part, where the rows are the variables and the columns the derivatives with respect to the variables, respectively set it.

.. function:: damap:getm(tbl [,m])

   Return the *matrix* of the coefficients of the monomials listed in :var:`tbl`.

.. function:: damap:setvar(v)
              damap:eye([e])
              damap:clear()

   Set the identity map around the point :var:`v`, the identity map multiplied by :var:`e` (default: :const:`1`), respectively clear the map.

Map Operations
--------------

.. function:: damap:compose(m2 [,r_])
              damap:inv([r_])
              damap:pinv(sel [,r_])

   Return the composition :math:`\mathcal{M}_1 \circ \mathcal{M}_2`, the inverse map, or the partial inverse of the variables selected by :var:`sel`, a *list* of *logical*.

.. function:: damap:translate(v [,r_])
              damap:eval(v [,r_])

   Return the map expanded around the point :var:`v`, i.e. the composition with :math:`v + \mathcal{I}`, respectively the value of the map at the deviations :var:`v`.

Lie Operators
-------------

.. function:: damap:exppb(f [,r_])

   Return :math:`e^{:f:}\mathcal{M}`, where :var:`f` is a damap holding a vector field or a GTPSA holding a Hamiltonian, which is converted by :expr:`id:exppb(H) == id:exppb(-id:vec2fld(H))`. A Hamiltonian needs one more order than its vector field, and the parameters are kept fixed.

.. function:: damap:logpb([m0] [,r_])

   Return the vector field of the map, i.e. the inverse of :func:`exppb`.

.. function:: damap:lieexppb(fs [,r_ [,inv]])

   Return the product of the exponentials of the vector fields of the *list* :var:`fs`.

.. function:: damap:factor_map([dir])

   Return the factorization of the map :math:`\mathcal{M} = \mathcal{L}\, e^{f\cdot\nabla}` or :math:`e^{f\cdot\nabla}\mathcal{L}` with :math:`\mathcal{L}` linear.

.. function:: damap:vec2fld(f [,s] [,r_])
              damap:fld2vec([f] [,s])

   Convert a generating function (Hamiltonian) to its vector field, and conversely.

.. function:: damap:liebra(g [,r_])
              damap:bchpb(g [,n] [,r_])

   Return the Lie bracket :math:`\langle f,g\rangle` of the vector fields :math:`f` (the damap) and :var:`g`, respectively their Baker-Campbell-Hausdorff combination with at most :var:`n` nested brackets (default: :const:`3`), i.e. :math:`f + g + \frac{1}{2}\langle f,g\rangle + \frac{1}{12}(\langle f,\langle f,g\rangle\rangle - \langle g,\langle f,g\rangle\rangle) - \frac{1}{24}\langle g,\langle f,\langle f,g\rangle\rangle\rangle`, equal to :expr:`(I:exppb(g)*I:exppb(f)):logpb()` up to the degree :math:`n+1`.

The truncation of the intermediate Lie brackets of a nonlinear field with a non-zero constant part can change the low order coefficients, as the high degrees feed the low ones. In this case, the field should be recentred with :func:`translate` at the incoming orbit, with guard orders checked by increasing the working order.

Conversions
-----------

.. function:: damap:convert(r [,tbl [,pb]])

   Copy the map into the damap :var:`r` of another descriptor, with the variables mapped by :var:`tbl` and the sign of the swapped pairs given by :var:`pb`.

.. function:: damap:toptc([r_])
              damap:fromptc([r_])

   Convert the longitudinal pair to (resp. from) the order and the sign of PTC, preserving the parameters. The method :func:`fromptc` extends the maps with less than six variables to six variables.

Input and Output
----------------

.. function:: damap:print([name] [,eps])
              damap:write(file [,name] [,eps])
              damap:read(file)

   Print or write the components of the map with the coefficients above :var:`eps`, respectively read a damap from a file.

.. function:: damap:dif(m2 [,r_] [,sum])

   Return the relative difference with the damap :var:`m2`, and print its summary if :var:`sum` is :const:`true`.

Operators
=========

.. function:: -m
              m + n, m - n

   Return the negation, the sum and the difference of the damaps term by term (also with numbers and GTPSA).

.. function:: m * n, m / n

   Return the composition :math:`m \circ n`, respectively :math:`m \circ n^{-1}`, of two damaps, or the product (resp. division) term by term with a number or a GTPSA.

.. function:: m ^ n

   Return the power :math:`n` of the map by composition, where :math:`n=-1` is the inverse.

.. function:: m == n

   Return :const:`true` if the maps are equal, the method :literal:`m:eq(n, tol)` comparing with the tolerance :var:`tol`.

The methods :literal:`add`, :literal:`sub`, :literal:`mul`, :literal:`div`, :literal:`pow`, :literal:`unm` and :literal:`eq` are the named versions of the operators.

Iterators
=========

The components of a damap are iterated by their indexes, e.g. :expr:`for i=1,#m do ... m[i] ... end` for the variables, while :func:`pairs` iterates over the extra fields attached to the damap (e.g. :literal:`status`).

Examples
========

The following example builds a map of order 2, composes it with its inverse, and evaluates it:

.. code-block:: mad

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

The following example builds the map of a thin sextupole from its Hamiltonian, and checks it against its vector field:

.. code-block:: mad

    local damap in MAD
    local printf in MAD.utility
    local id = damap { nv=6, mo=3 }
    local H = .1*(id.x^3-3*id.x*id.y^2)/6
    local kick = id:exppb(H)
    local z = kick:eval{1e-3,0,0,0,0,0}
    printf("%.6e %.6e\n", z[1], z[2]) -- 1.000000e-03 -5.000000e-08
    local field = -id:vec2fld(H)
    print(kick:eq(id:exppb(field))) -- true
