.. index::
   Differential algebraic maps
   Taylor Series
   Truncated Power Series Algebra, TPSA

***************************
Differential Algebraic Maps
***************************

This chapter describes real :type:`damap` and complex :type:`cdamap` objects as supported by MAD-NG. They represent the nonlinear maps of the beam physics, possibly with parameters (knobs), and their vector fields, with the operations of Lie algebra. Their constructors are in the :mod:`MAD` environment, and they are handled by their methods.

Introduction
============

A differential algebraic map (damap) is a list of GTPSA, one per variable, sharing the same descriptor (see :doc:`Differential Algebra <mad_mod_diffalg>`), which represents the truncated Taylor expansion of a map :math:`\vec{z}_{\text{out}} = \mathcal{M}(\vec{z}_{\text{in}})` around a point, the orbit, possibly depending on parameters (knobs). The commands :doc:`track <mad_cmd_track>`, :doc:`cofind <mad_cmd_cofind>` and :doc:`twiss <mad_cmd_twiss>` track damaps through the elements to compute the one-turn maps, the normalizing maps and the optical functions at any order, see the attribute :literal:`mapdef` of :var:`track`. A new damap is the identity map, i.e. each variable is the sum of its value (the orbit, zero by default) and of its own first order monomial.

The 6D damaps have the canonical variables :literal:`x`, :literal:`px`, :literal:`y`, :literal:`py`, :literal:`t`, :literal:`pt` (see :doc:`Optics <mad_phy_optics>`), accessible by index or by name, e.g. :expr:`m[1]` or :expr:`m.x`, and the parameters follow the variables, e.g. :expr:`m[7]` or :expr:`m.k1` if named. The variables and the parameters are GTPSA of the descriptor of the map, the parameters being shared by the copies of the map.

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

The following example checks the physics of a native element against the theory: the map of a thin :var:`multipole` with :literal:`knl[1]` equal to :literal:`angle`, tracked as a damap, is compared coefficient by coefficient with the flows :math:`e^{:H:}` built by :func:`exppb` on the identity damap, for the Hamiltonian of the thin bend :math:`H = \theta x\,(1-p_z)` (exact) and for its paraxial limit :math:`H = -\theta x\,\delta` (:math:`p_z \approx 1+\delta`, the first order thin dipole of the MAD-X track). The comparison stops at the degree 4, below the order 5 of the damap, as the Hamiltonian needs one more order than its flow. The difference with the exact flow is divided by 8 when the angle is halved, i.e. it is of order :math:`\theta^3`, the error of the symmetric splitting of the multipole in a half rotation, the kick and a half rotation (see :doc:`elements <mad_gen_elements>`). The difference with the paraxial flow is divided by 2, i.e. it is of order :math:`\theta`: it is the kinematic term :math:`\theta x\,(1+\delta-p_z) \approx \theta x\,(p_x^2+p_y^2)/(2(1+\delta))` neglected by the paraxial approximation.

.. code-block:: mad

    local damap, beam, sequence, track in MAD
    local multipole in MAD.element
    local sqrt in MAD.gmath
    local printf in MAD.utility
    local bm = beam { particle='proton', energy=1.2 }
    local id = damap { nv=6, mo=5 }
    local dp1 = sqrt(1 + 2*id.pt/bm.beta + id.pt^2)     -- 1+delta
    local pz  = sqrt(dp1^2 - id.px^2 - id.py^2)
    for _,ang in ipairs{0.02, 0.01} do
      local He  = ang*id.x*(1-pz)                       -- exact thin bend
      local Hp  = ang*id.x*(1-dp1)                      -- paraxial thin bend
      local seq = sequence { l=1, refer='entry',
                    multipole 'b' { at=0, knl={ang}, angle=ang } }
      local _, mf = track { sequence=seq, beam=bm, X0=id, range='b', save=false }
      local fe, fp = id:exppb(He), id:exppb(Hp)         -- flows exp(:H:) id
      local de, dp = 0, 0
      for i=1,6 do                       -- degrees < 5: H needs one more order
        de = math.max(de, (mf[1][i]-fe[i]):cutord(5):norm())
        dp = math.max(dp, (mf[1][i]-fp[i]):cutord(5):norm())
      end
      printf("%.3e %.3e\n", de, dp)
    end                                 -- 1.136e-04 1.676e-01
                                        -- 1.417e-05 8.350e-02

Constructors
============

The constructors are directly available from the :mod:`MAD` environment.

.. function:: damap ({...})
              cdamap ({...})

   Return a real or complex damap set to the identity, specified either by the orders of the planes (6D maps):

   - :var:`xy` the order of the transverse variables :literal:`x`, :literal:`px`, :literal:`y`, :literal:`py` (default: :const:`1`);
   - :var:`pt` the order of the longitudinal variables :literal:`t`, :literal:`pt` (default: :var:`xy`), the order of the variables being :math:`\max(xy, pt)` and, if :var:`pt` differs from :var:`xy`, the orders of the variables and of the parameters the exponents :var:`no` :expr:`{xy, xy, xy, xy, pt, pt, po, ...}`;
   - :var:`np` the number of parameters (default: :const:`0`), of order :var:`po` (default: :const:`1` if :var:`np` :math:`>0`), with :var:`ko` the order of their cross terms (default: :const:`1`, none) and :var:`to` the total order (default: :var:`mo` + :var:`po`);

   or, if one of :var:`mo`, :var:`vo` or :var:`no` is given, by the arguments of :func:`gtpsad`, i.e. :var:`nv` variables of order :var:`mo` (or the orders :var:`no` per variable and parameter), with :var:`np` parameters of order :var:`po`. In both cases:

   - :var:`vn` renames the variables (default: the canonical names for :var:`nv` :math:`\leq 6`, see :func:`cvname`);
   - :var:`pn` names the parameters (default: none), which requires one name per variable in :var:`vn` when :var:`nv` :math:`>6`, and the names must be unique.

   The variables are allocated at the total order :var:`to` (:literal:`d.mo`), the parameters at :expr:`max(no[i], ko)`, so that their products keep the allowed pure and mixed powers (e.g. with :expr:`no=1` for each parameter, :expr:`po=2` and :expr:`ko=2`, :expr:`a*b` is kept but not :expr:`a^2`). The orders :var:`no` limit the exponent of each variable and parameter in the monomials (e.g. :expr:`pt=1` keeps the terms linear in :literal:`pt`), so the coefficients of the allowed monomials are those of the map without these limits. The command :func:`track` expects :literal:`x`, :literal:`px`, :literal:`y`, :literal:`py` at the variables order :var:`mo`, and :literal:`t`, :literal:`pt` of order at most :var:`mo` when :literal:`pt` stays constant (5D) or exactly :var:`mo` when :literal:`pt` changes (6D: RF cavities, radiation); it warns otherwise. If the closed orbit depends on the parameters (e.g. orbit knobs), the map at the closed orbit is exact up to the total order :var:`mo` only: use :expr:`to=mo` with :var:`mo` the total order needed.

   With :expr:`mo=0` (or :expr:`vo=0`) the damap has parameters only: the variables are not set to the identity and their terms stay zero, the total order is :expr:`to <= po` (default: :var:`po`), and :var:`no` is not allowed. The command :func:`track` then gives the orbit (as the tracking of a particle) and its derivatives with respect to the parameters up to the order :var:`po`, e.g. :expr:`damap{nv=6, mo=0, np=N, po=1}` for the first order response of the orbit to :literal:`N` kickers. The commands :func:`cofind`, :func:`twiss` and the normal forms need the variables part.

   Example: :expr:`damap{xy=2, pt=3}`, :expr:`damap{nv=4, mo=3}`, :expr:`damap{np=2, pn={'k1','k2'}}`, :expr:`damap{mo=0, np=2, pn={'k1','k2'}}`.

Orders
======

The monomials kept in the components of a damap are set by the orders of its descriptor (see :func:`gtpsad`): the order of each variable (its maximum exponent, given by :var:`xy` and :var:`pt`, or by :var:`mo` or :var:`no`), the order :var:`mo` of the variables (their maximum total degree), the order :var:`po` of the parameters, the order :var:`ko` of their cross terms, and the total order :var:`to`. Each component is allocated at the total order and holds only the valid monomials, e.g. :expr:`damap{xy=3}` has 84 coefficients per component and :expr:`damap{xy=3, pt=1}` 70, and :expr:`damap{xy=2, np=2, po=2}` has 140 coefficients, 168 with :expr:`ko=2` (cross terms of the two parameters) and 44 with :expr:`to=2`. Reading an invalid monomial is an error.

The products and the functions of the components never lower the exponents, so the coefficients kept do not depend on the monomials removed by the orders: they are those of the map without these limits, e.g. the coefficient of :math:`x^2 p_t` of :math:`(x+p_x+p_t)^3` is the same with or without :expr:`pt=1`. This is the case of the maps computed by :func:`track`, where the orbit is in the constant part of the components. A composition with a map that has a constant part (e.g. :func:`translate`, or :expr:`m*n` with an orbit in :var:`n`) feeds the removed monomials into the kept ones, which are then not exact, as for the truncation at the total order (see :func:`bchpb`).

.. code-block:: mad

    local damap in MAD
    local a, b = damap { xy=3 }, damap { xy=3, pt=1 }  -- pt limited to the exponent 1
    print(a:maxlen(), b:maxlen())                      -- 84 70
    local fa, fb = (a.x+a.px+a.pt)^3, (b.x+b.px+b.pt)^3
    print(fa:get'200001', fb:get'200001')              -- 3 3 (x^2 pt: exact)
    print(b.x.d:isvalid'100002')                       -- false (x pt^2 not kept)
    a.x, b.x = a.x+0.2*a.pt^2, b.x+0.2*b.pt^2          -- the pt^2 term is not kept in b
    local ta, tb = a:translate{0,0,0,0,0,1e-2}, b:translate{0,0,0,0,0,1e-2}
    print(ta.x:get'000001', tb.x:get'000001')          -- 0.004 0 (fed by the pt^2 term)

The orders expected by :func:`track` for the physics of beams are given with the constructor above.

Attributes
==========

.. constant:: damap.x, damap.px, damap.y, damap.py, damap.t, damap.pt

   The GTPSA of the variables, also accessible by index, e.g. :expr:`m[1]`, and the parameters by their index or their name. Assigning a number to a variable resets it to this value plus its own first order monomial and clears its other coefficients, i.e. :expr:`m.x = 1e-3` sets the orbit of an identity component, while assigning a GTPSA copies it, e.g. :expr:`m.x = m.x + 0.5*m.px`. The same holds for a parameter: :expr:`m.k1 = 0.5` (or by its index) sets its value and keeps its own monomial. Assigning another value to a new key attaches an extra field, a GTPSA being kept with the components. The length operator :expr:`#m` returns the number of variables.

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
              damap:maxlen([o])

   Return the number of variables, the number of parameters, the maximum order, and the number of coefficients of the components up to the order :var:`o` (default: their working order), e.g. :expr:`damap{xy=3}:maxlen()` is :const:`84` and :expr:`damap{xy=3}:maxlen(1)` is :const:`7`.

.. function:: damap:mord([hi])

   Return the highest working order of the variables components, or their highest current polynomial order if :var:`hi` is :const:`true`.

.. function:: damap:trunc([o])

   Set the working orders of the variables components to :var:`o` (one order or a *list* per component, omitted orders restore the allocated orders) and return their previous orders as a *list*. The parameters are unchanged.

.. function:: damap:getord(o [,r_])
              damap:cutord(o [,r_])
              damap:clrord(o)

   Apply the methods of the same names of GTPSA to each component, see :doc:`Differential Algebra <mad_mod_diffalg>`, i.e. return the map with only the order :var:`o`, respectively without the orders below or above :var:`o`, or clear the order :var:`o` in place and return the map.

Cloning
-------

.. function:: damap:same([e])
              damap:copy([r_] [,e])

   Return a new damap of the same structure, sharing the parameters unless :var:`e` is :const:`true` (or a number for a real damap from a complex one, a complex for a complex damap from a real one), respectively a copy of the damap into :var:`r_`, a damap of the same descriptor, or into :expr:`m:same(e)`. With :var:`e`, the parameters are copied too, otherwise they are shared. The extra fields are copied.

.. function:: damap:real([r_])
              damap:imag([r_])
              damap:cplx(re, im [,r_])

   Return the real part, the imaginary part of a complex damap (a real damap is its own real part and has a zero imaginary part), or the complex damap built from two real damaps, one of them may be :const:`nil` for a zero part. The parameters are not shared with the result.

Orbit and Linear Part
---------------------

.. function:: damap:get0([v])
              damap:set0(v [,a])

   Return the constant terms (the orbit) into the *iterable* :var:`v` (default: a new *vector*), respectively set them to :math:`a\,c + v` where :math:`c` is the current constant term (default :expr:`a=0`), with :var:`v` a number for all the variables, a *list* by index or a *mappable* by name, e.g. :expr:`m:set0{x=1e-3}` sets :literal:`x` and clears the other constant terms, while :expr:`m:set0(x0, 1)` adds :literal:`x0` to the orbit.

.. function:: damap:clr0()

   Keep the orbit, set the linear part to the identity and clear the higher orders.

.. function:: damap:get1([m])
              damap:set1(m)

   Return the *matrix* of the linear part, where the rows are the variables and the columns the derivatives with respect to the variables, respectively set it.

.. function:: damap:getm(tbl [,m])

   Return the *matrix* (into :var:`m` if given) of the coefficients of the monomials listed in the rows of :var:`tbl`, each row :literal:`tbl[i]` being a *list* of monomials of the component :literal:`tbl[i].var` (default: :var:`i`), e.g. :expr:`m:getm{{'1','01'},{'1','01'}}` returns the upper left block of the linear part.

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

   Return the vector field of the map, i.e. the inverse of :func:`exppb`, starting from the initial guess :var:`m0` of the vector field if given.

.. function:: damap:lieexppb(fs [,r_ [,inv]])

   Return :math:`e^{:f_1:} e^{:f_2:} \cdots \mathcal{M}`, the product of the exponentials of the vector fields of the *list* :var:`fs`, applied from :literal:`fs[1]` to :literal:`fs[fs.n or #fs]`, or in the reverse order if :literal:`fs.dir` is :const:`-1`. With :expr:`inv=-1`, the vector fields are negated in the same order (the inverse also needs :expr:`fs.dir=-1`).

.. function:: damap:factor_map([l] [,dir])

   Return the vector field :math:`f` and the map :math:`\mathcal{L}` of the factorization :math:`\mathcal{M} = \mathcal{L}\, e^{f\cdot\nabla}` if :var:`dir` is :const:`1` (default), or :math:`\mathcal{M} = e^{f\cdot\nabla}\mathcal{L}` otherwise, where :math:`\mathcal{L}` is the damap :var:`l` (default: the linear part :expr:`m:getord(1)`).

.. function:: damap:vec2fld(f [,s] [,r_])
              damap:fld2vec([f] [,s])

   Convert the GTPSA :var:`f` of a generating function (Hamiltonian) to its vector field :math:`-J\nabla f`, and conversely the vector field of the damap to its generating function, into the GTPSA :var:`f` if given. With :expr:`s=true`, the vector field is multiplied by :math:`-2i` (resp. the function by :math:`i/2`), which gives a complex result. With an odd number of variables, the last one (e.g. :literal:`pt` in 5D) is not a canonical pair and is left out.

.. function:: damap:liebra(g [,r_])
              damap:bchpb(g [,n] [,r_])

   Return the Lie bracket :math:`\langle f,g\rangle` of the vector fields :math:`f` (the damap) and :var:`g`, respectively their Baker-Campbell-Hausdorff combination with at most :var:`n` nested brackets (default: :const:`3`), i.e. :math:`f + g + \frac{1}{2}\langle f,g\rangle + \frac{1}{12}(\langle f,\langle f,g\rangle\rangle - \langle g,\langle f,g\rangle\rangle) - \frac{1}{24}\langle g,\langle f,\langle f,g\rangle\rangle\rangle`, equal to :expr:`(I:exppb(g)*I:exppb(f)):logpb()` up to the degree :math:`n+1`.

The truncation of the intermediate Lie brackets of a nonlinear field with a non-zero constant part can change the low order coefficients, as the high degrees feed the low ones. In this case, the field should be recentred with :func:`translate` at the incoming orbit, with guard orders checked by increasing the working order.

Conversions
-----------

.. function:: damap:convert(r [,tbl [,pb]])

   Copy the map into the damap :var:`r` of another descriptor (or in place if :var:`r` is :literal:`'in'`), with the variables and parameters mapped by the *list* of indexes :var:`tbl` (component :var:`i` goes to :literal:`tbl[i]`), and the sign of the monomials of the swapped pairs given by :var:`pb` (:const:`0`, :const:`1` or :const:`-1`, default :const:`0`).

.. function:: damap:toptc([r_])
              damap:fromptc([r_])

   Convert the longitudinal pair to (resp. from) the order and the sign of PTC, for maps without parameters as in PTC. The method :func:`fromptc` extends the maps with less than six variables to six variables.

Input and Output
----------------

.. function:: damap:print([name] [,all] [,eps])
              damap:write(file [,name] [,all] [,eps])
              damap:read([file] [,kind] [,vname])

   Print or write the components of the map (and the parameters if :var:`all` is :const:`true`) with the coefficients above :var:`eps`, under a header with the number of components, the type and the :var:`name` (no header if :var:`name` is :literal:`"no-header"`), respectively read a damap from a file (default: the standard input) written by :func:`write` and return it with its name. The header can be given by :var:`kind` and the names of the variables by :var:`vname`; the parameters of the damap read are its own.

.. function:: damap:dif(m2 [,r_] [,sum])

   Return the damap of the relative differences :math:`(m_i - m_{2,i})/\max(|m_i|,1)` of the coefficients, and also their summary if :var:`sum` is :const:`true`, a *list* with a method :literal:`print`.

Operators
=========

.. function:: -m
              m + n, m - n

   Return the negation, the sum and the difference of the damaps term by term, also with numbers or complex numbers added to each component; a real damap with a complex operand gives a complex damap. GTPSA operands are not supported.

.. function:: m * n, m / n

   Return the composition :math:`m \circ n`, respectively :math:`m \circ n^{-1}`, of two damaps, or the product (resp. division) of each component by a number or a complex number, and :expr:`a/m` returns :math:`a\,m^{-1}`. GTPSA operands are not supported.

.. function:: m ^ n

   Return the power :math:`n` of the map by composition, for an integer :math:`n`, where :math:`n=0` is the identity and :math:`n<0` the power of the inverse.

.. function:: m == n

   Return :const:`true` if the maps have the same components or the same number of variables and equal components, the method :literal:`m:eq(n, tol)` comparing the coefficients with the tolerance :var:`tol` (default: :const:`0`).

The methods :literal:`add`, :literal:`sub`, :literal:`mul`, :literal:`div`, :literal:`pow`, :literal:`unm` and :literal:`eq` are the named versions of the operators.

Iterators
=========

The components of a damap are iterated by their indexes, e.g. :expr:`for i=1,#m do ... m[i] ... end` for the variables, while :func:`pairs` iterates over the extra fields attached to the damap (e.g. :literal:`status`).

Verified properties
===================

The following properties were checked on the damap of order 4 (6 variables) of a cell of 10 m at 450 GeV (protons), tracked with :expr:`method=4, nslice=4`: a thin sextupole :literal:`knl[3]=0.5` and a thin octupole :literal:`knl[4]=50` at the entry, and quadrupoles of 1 m with :literal:`k1` :math:`=\pm 0.1` m\ :sup:`-2` at 1 m and 6 m. The differences are the largest over the coefficients or the coordinates.

- **Inverse:** :math:`\mathcal{M}\circ\mathcal{M}^{-1}` and :math:`\mathcal{M}^{-1}\circ\mathcal{M}` equal the identity to :math:`5\cdot 10^{-11}` and :math:`3\cdot 10^{-9}`, i.e. :math:`2\cdot 10^{-13}` and :math:`4\cdot 10^{-14}` relative to the largest coefficient of :math:`\mathcal{M}` (:math:`3\cdot 10^2`) and of :math:`\mathcal{M}^{-1}` (:math:`8\cdot 10^4`).
- **Evaluation:** :func:`eval` of the map at :math:`x = y = a`, :math:`p_x = -p_y = p_t = a/10`, :math:`t=0` agrees with the particle tracked from the same coordinates to :math:`7.5\cdot 10^{-14}`, :math:`2.5\cdot 10^{-12}` and :math:`8.5\cdot 10^{-11}` for :math:`a = 1, 2, 4` mm, i.e. it grows as :math:`a^5`, the first order truncated by the map of order 4.
- **Lie generator:** the map of a thin sextupole :literal:`knl[3]` :math:`=k_2l` is a pure kick, hence it is exactly :math:`e^{:f:}`. :func:`logpb` followed by :func:`fld2vec` gives the generating function :math:`-k_2l\,(x^3 - 3xy^2)/6`, i.e. minus the Hamiltonian of the kick, consistently with :expr:`id:exppb(H) == id:exppb(-id:vec2fld(H))`, to the last bit. :func:`exppb` of this vector field gives back the map exactly.
