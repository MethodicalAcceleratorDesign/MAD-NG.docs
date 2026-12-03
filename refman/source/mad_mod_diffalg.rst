.. index::
   Differential algebra
   Taylor Series
   Generalized Truncated Power Series Algebra, GTPSA

********************
Differential Algebra
********************

This chapter describes real :type:`tpsa` and complex :type:`ctpsa` objects as supported by MAD-NG. They are truncated `Taylor series <https://en.wikipedia.org/wiki/Taylor_series>`_ in several variables and parameters, handled by the `Generalized Truncated Power Series Algebra <https://accelconf.web.cern.ch/ipac2015/papers/mopje039.pdf>`_ [GTPSA]_: any function computed on them gives its value and all its derivatives up to the order of the series, to the accuracy of the rounding. Their constructors are in the :mod:`MAD` environment, and their methods are also generic functions of the module :mod:`MAD.gmath`. The maps of the beam physics are lists of GTPSA, see :doc:`Differential Algebraic Maps <mad_mod_diffmap>`.

Examples
========

The following example computes a function of two variables at the order 4 and reads its derivatives:

.. code-block:: mad

    local gtpsad, tpsa, ctpsa in MAD
    local d = gtpsad(2, 4)                -- 2 variables, max order 4
    local x, y = tpsa(d):setvar(0.5, 1), tpsa(d):setvar(0, 2) -- x=0.5+dx, y=dy
    local f = x:sin()*y + x^2             -- function of (x, y) at order 4
    print(f:get'00', f:get'10', f:get'11') -- f, df/dx, d2f/dxdy at (0.5,0)
                                          -- 0.25 1 0.87758256189037
    print(f:get_idx'11', d:maxlen(), f:mord())           -- 5 15 4
    print(f:eval{0.6, 0.1})               -- 1.2988085506562 (order 4 polynomial at dx=0.6, dy=0.1)
    print(f:deriv(2):get'00', f:cutord(-2):get'11')      -- 0.4794255386042 0
    for i,c,m in f:iter '00' do io.write(tostring(m), ' ') end print()
                                          -- 00 10 01 20 11 21 31
    local c = ctpsa(d):setvar(1i, 1)
    print((c*c):get'00')                  -- -1+0i

Constructors
============

The constructors for GTPSA are directly available from the :mod:`MAD` environment. Note that real and complex GTPSAs of zero order are allowed and behave like scalars, but descriptors with zero as maximum order are not allowed. GTPSA are thread-safe but not the descriptors, i.e. :func:`gtpsad` and :func:`gtpsad_del` should only be called by the master thread.

.. function:: tpsa ([td_,] mo_)
              ctpsa ([td_,] mo_)

   Return a real or complex GTPSA filled with zeros. If the GTPSA descriptor :var:`td` is omitted, the current descriptor is used, see :func:`gtpsad`, and if :var:`td` is a GTPSA, its descriptor is used. If :var:`mo` is omitted, the maximum order of the descriptor is used, or the order of the GTPSA :var:`td`. 

.. function:: gtpsad (nv_, mo_, np_, po_, no_, ko_, to_)
              gtpsad ({nv=, mo=, np=, po=, no=, ko=, to=})

   Return a descriptor suitable for creating and using real or complex GTPSA with the structure defined by the arguments where:

   - :var:`nv` defines the number of variables.

   - :var:`mo` defines the maximum order of the variables (alias :var:`vo` in the table form).

   - :var:`np` defines the number of parameters (knobs), ordered after the variables.

   - :var:`po` defines the maximum order of the parameters.

   - :var:`ko` defines the maximum order of the cross terms of the parameters, i.e. of the monomials with two or more parameters (default :const:`1`: no cross terms).

   - :var:`to` defines the maximum total order, with :math:`mo \leq to \leq mo+po` (default :math:`mo+po`, e.g. :expr:`to=mo` for parametric orders below :var:`mo`); it is the maximum order :literal:`d.mo` of the descriptor.

   - :var:`no` defines the maximum order of each variable and parameter individually. The list holds up to :var:`nv+np` :math:`\leq 100000` orders, the missing orders are set to :var:`mo` for the variables and to :math:`\max(po,1)` for the parameters, and :var:`mo` and :var:`po` are at least the largest orders in :var:`no`.

   A monomial :math:`x^a p^b` is valid if :math:`a \leq no_{vars}`, :math:`|a| \leq mo`, :math:`b \leq no_{pars}`, :math:`|b| \leq po`, :math:`|b| \leq ko` if :math:`p^b` has two or more parameters, and :math:`|a|+|b| \leq to`.

   The returned descriptor is automatically set as the new default descriptor used to create GTPSA when :var:`td` is not supplied to :func:`tpsa` and :func:`ctpsa`. It is also saved in a list of registered descriptors to be returned by :func:`gtpsad` when the same structure is requested multiple times, i.e. descriptors are unique for a given input.

   Default: :expr:`nv=6`, :expr:`mo=1`, :expr:`np=0`, :expr:`po=0`, :expr:`ko=1`, :expr:`to=mo+po`, :expr:`no=nil`

   The descriptor provides the fields :literal:`d.mo` (total order :var:`to`), :literal:`d.vo`, :literal:`d.po`, :literal:`d.ko`, and the methods :literal:`d:nvnp()` (returning :var:`nv`, :var:`mo` of the variables, :var:`np`, :var:`po`), :literal:`d:maxord()`, :literal:`d:maxlen([mo])` (the number of coefficients up to the order :var:`mo`), :literal:`d:get_idx(m)` and :literal:`d:get_mono(i)` (conversion between monomials and indexes of the coefficients, from :const:`1`), :literal:`d:isvalid(m)` and :literal:`d:isvalid_sparse(sm)`, and the iterators on the monomials :literal:`d:nxtbyord(m)` and :literal:`d:nxtbyvar(m)`, which advance the *monomial* :var:`m` to the next valid monomial by order (i.e. in the order of the coefficients) or by variable, and return its index (from :const:`1`, i.e. as :literal:`get_idx` for :literal:`nxtbyord`) and the monomial, or :const:`0` if there is no more valid monomial.

.. function:: gtpsad_del (td_)

   Destroy the descriptor :var:`td`, assuming that there are no more GTPSAs belonging to that descriptor in memory. If :var:`td` is omitted, all registered descriptors will be destroyed. *It is the user's responsibility to ensure that this constraint is satisfied, as MAD-NG does not keep track of created GTPSAs*. Using GTPSA belonging to released descriptors results in undefined behavior, most likely a "segmentation fault".

   In principle, very few descriptors are created during a run. MAD-NG can handle up to 250 different descriptors at a time. Therefore, a common policy is to never release descriptors, or to release them all before exiting the process, e.g. to detect memory leaks.

Attributes
==========

.. constant:: tpsa.mo

   The maximum order of the real or complex GTPSA, which may be lower than the maximum order reported by its descriptor.

.. constant:: tpsa.uid

   A 32-bit integer useful to store user-defined id.

.. constant:: tpsa.d

   The descriptor of the real or complex GTPSA.

Functions
=========

.. function:: is_tpsa (a)
              is_ctpsa (a)

   Return :const:`true` if :var:`a` is respectively a real or complex GTPSA, :const:`false` otherwise. These functions are only available from the module :mod:`MAD.typeid`.

.. function:: isa_tpsa (a)

   Return :const:`true` if :var:`a` is a real or complex GTPSA (i.e. is-a GTPSA), :const:`false` otherwise. This function is only available from the module :mod:`MAD.typeid`.

.. function:: is_gtpsad (a)

   Return :const:`true` if :var:`a` is a descriptor for real or complex GTPSA, :const:`false` otherwise. This function is only available from the module :mod:`MAD.typeid`.

Methods
=======

In the following methods, :var:`r_` is an optional result GTPSA, and the methods return the GTPSA itself or the result. A monomial :var:`m` is a *string* of exponents (e.g. :literal:`'102'` for :math:`x_1 x_3^2`), a *list* (e.g. :literal:`{1,0,2}`) or a :doc:`monomial <mad_mod_monomial>`, where the trailing zeros can be omitted, or an index of coefficient. A sparse monomial :var:`sm` is a *list* :literal:`{iv1, ord1, iv2, ord2, ...}`. The coefficients are numbered from :const:`1` (the constant term) by increasing order, and they are the Taylor coefficients, i.e. the derivatives divided by the factorials of the exponents.

Sizes and Indexing
------------------

- :literal:`tpsa:nv()` and :literal:`tpsa:np()` return the number of variables and the number of parameters (followed by their order :var:`po`) of the descriptor, :literal:`tpsa:maxord()` its maximum order, and :literal:`tpsa:maxlen([mo])` the number of coefficients up to the order :var:`mo` (default: :literal:`tpsa.mo`).
- :literal:`tpsa:mord([hi])` returns the working order of the GTPSA, or its current polynomial order if :var:`hi` is :const:`true`, and :literal:`tpsa:mlen([hi])` the number of coefficients through that order.
- :literal:`tpsa:desc()` returns the descriptor, :literal:`tpsa:nam()` and :literal:`tpsa:setnam(s)` get and set the name of the GTPSA.
- :literal:`tpsa:isnul()` returns :const:`true` if all the coefficients are zero, :literal:`tpsa:isval()` if the GTPSA is a constant, and :literal:`tpsa:isvalid()` if it is consistent.
- :literal:`tpsa:get_idx(m)`, :literal:`tpsa:get_idx_sparse(sm)` and :literal:`tpsa:get_mono(i)` convert between monomials and indexes, :literal:`tpsa:density(typ)` returns the density of non-zero coefficients (:var:`typ` :math:`=0`), or with statistics (:var:`typ` :math:`>0`).

Getters and Setters
-------------------

- :literal:`tpsa:get0()` and :literal:`tpsa:set0([a,] b)` get and set the constant term (:math:`a\,t_0 + b`).
- :literal:`tpsa:get(m)` and :literal:`tpsa:set(m, [a,] b)` get and set the coefficient of the monomial :var:`m` (:math:`a\,t_m + b`), :literal:`tpsa:get_sparse(sm)` and :literal:`tpsa:set_sparse(sm, [a,] b)` do the same with a sparse monomial.
- :literal:`tpsa:getvec(i, n|v)` and :literal:`tpsa:setvec(i, v)` get and set the coefficients from the index :var:`i` from or to a *vector* or a *list*.
- :literal:`tpsa:clear()` sets all the coefficients to zero, :literal:`tpsa:setval(v0)` sets the GTPSA to the constant :var:`v0`, :literal:`tpsa:setvar(v0, iv, [scl])` to :math:`v_0 + \text{scl}\,\delta x_{iv}` (the variable :var:`iv`), :literal:`tpsa:setprm(v0, ip)` to :math:`v_0` plus the parameter :var:`ip` (the allocated order must be at least 1), and :literal:`tpsa:fill(v)` fills all the coefficients with :var:`v`.
- :literal:`tpsa:totable([prm])` returns a *table* mapping the monomials (as strings) to the coefficients, and :literal:`tpsa:fromtable(t)` sets the GTPSA from such a *table*.
- :literal:`tpsa:cpy(m, r)` and :literal:`tpsa:cpy_sparse(sm, r)` copy the coefficient of the monomial :var:`m` (or of the sparse monomial :var:`sm`) to :var:`r`.
- :literal:`tpsa:iter([m], [i])` iterates over the non-zero coefficients, see `Iterators`_.

Orders
------

- :literal:`tpsa:trunc([o])` changes the working order of the GTPSA and returns its previous order, the order cannot exceed the allocated order and omitting :var:`o` restores that limit. Reducing the order discards the higher terms, the other GTPSA and the descriptor are unchanged.
- :literal:`tpsa:getord(o, [r])` keeps only the order :var:`o`, :literal:`tpsa:cutord(o, [r])` keeps the orders :math:`< o` (:math:`o > 0`) or :math:`> -o` (:math:`o < 0`), :literal:`tpsa:clrord(o)` clears the order :var:`o` in place.
- :literal:`tpsa:sclord([inv, [prm], [r]])` returns the GTPSA with the coefficients of order :math:`k` multiplied (divided if :var:`inv`) by :math:`k`, where :math:`k` includes the orders of the parameters only if :var:`prm` is :const:`true`, the constant term being kept and the other coefficients with :math:`k=0` (monomials of the parameters only, when :var:`prm` is not :const:`true`) being cleared.
- :literal:`tpsa:maxbyord([v])` returns the index of the largest coefficient in absolute value, and the *ivector* :var:`v` (default size :expr:`tpsa.mo+1`) of the indexes of the largest coefficient of each order (:const:`0` for a null order).

Cloning
-------

.. function:: tpsa:copy (r_)

   Return a GTPSA or :var:`r` filled with a copy of the real or complex GTPSA :var:`tpsa`. An existing :var:`r` must have the same descriptor (an error is raised otherwise) and can have any order: the result is truncated at the order of :var:`r` if it is lower, and its higher orders are zero if it is higher. The same holds for the result :var:`r` of :literal:`getord`, :literal:`cutord` and :literal:`sclord`.

.. function:: tpsa:same (v_, mo_)

   Return a GTPSA of the same descriptor filled with zeros, with elements of the type of :var:`v` (real or complex) and with :var:`mo` maximum order. Use :expr:`tpsa:same(nil, mo)` to change the order, not :expr:`tpsa:same(mo)`. Default: :expr:`v_ = tpsa:get0()`, :expr:`mo_ = tpsa.mo`.

.. function:: tpsa:convert (r, [tbl], [pb])

   Return :var:`r` filled with the GTPSA converted to the descriptor of :var:`r` (possibly of higher order), with the variables mapped by the *list* :var:`tbl`.

Algebra Methods
---------------

- :literal:`tpsa:deriv(iv|m)` and :literal:`tpsa:integ(iv)` return the derivative by the variable :var:`iv` (or the monomial :var:`m`) and the integral by the variable :var:`iv`.
- :literal:`tpsa:poisbra(t2, [nv])` returns the Poisson bracket with :var:`t2`.
- :literal:`tpsa:eval(x)` returns the value at the deviations :var:`x` (a *list* or a *vector*) from the expansion point.
- :literal:`tpsa:abs([r_])` returns :math:`|x|` as :math:`x` or :math:`-x` following the sign of the constant term (including :math:`-0`), :literal:`tpsa:norm()` returns the sum of the absolute values of the coefficients, :literal:`tpsa:dif(t2, [r_])` the GTPSA of the relative differences :math:`(t_i - t_{2,i})/\max(|t_i|,1)` of the coefficients, and :literal:`tpsa:divc(t2, [r_], [tol])` the division with a check of the constant term.
- :literal:`tpsa:scl(v, [r_])` returns :math:`v\,t` (in :var:`r_`), and :literal:`tpsa:acc([v], r)` accumulates :math:`v\,t` in :var:`r`, i.e. :math:`r \mathrel{+}= v\,t`.
- The fused operations :literal:`axpb` (:math:`a x + b`), :literal:`axpbypc` (:math:`a x + b y + c`), :literal:`axypb` (:math:`a x y + b`), :literal:`axypbzpc`, :literal:`axypbvwpc`, :literal:`ax2pby2pcz2` (:math:`a x^2 + b y^2 + c z^2`), :literal:`axpsqrtbpcx2` (:math:`a x + \sqrt{b + c x^2}`), :literal:`logaxpsqrtbpcx2` and :literal:`logxdy` (:math:`\log(x/y)`) avoid temporaries.
- The generic functions of the :doc:`gmath <mad_mod_functions>` module apply to the GTPSA, e.g. :literal:`inv`, :literal:`invsqrt`, :literal:`sqrt`, :literal:`exp`, :literal:`log`, :literal:`sin`, :literal:`cos`, :literal:`tan`, :literal:`cot`, :literal:`sinh`, :literal:`cosh`, :literal:`tanh`, :literal:`coth`, :literal:`asin`, :literal:`acos`, :literal:`atan`, :literal:`acot`, :literal:`asinh`, :literal:`acosh`, :literal:`atanh`, :literal:`acoth`, :literal:`sinc`, :literal:`sinhc`, :literal:`asinc`, :literal:`asinhc`, :literal:`erf`, :literal:`erfc`, :literal:`erfcx`, :literal:`erfi`, :literal:`wf`, :literal:`hypot`, :literal:`hypot3`, :literal:`atan2`, :literal:`sincos`, :literal:`sincosh` and the functions of square roots :literal:`sincosq`, etc. The results are allocated at the order of the input by default: to retain higher nonlinear orders of a parameter, supply a result with that order, e.g. :expr:`sin(p, p:same(nil, 4))`. An error "invalid domain" is raised when the constant term is outside the domain of the function or at a singular point of its derivatives, e.g. :literal:`log`, :literal:`sqrt` and :literal:`invsqrt` of a real constant term :math:`\leq 0`, :literal:`inv` of :math:`0`, :literal:`asin` and :literal:`acos` at :math:`\pm 1`, :literal:`atan`, :literal:`acot` and :literal:`asinh` of a *ctpsa* at :math:`\pm i`, and for :expr:`num ^ tpsa` with :math:`num \leq 0`, respectively :expr:`num ^ ctpsa` with :math:`num = 0`. The coefficients of the functions are computed to a relative error of a few :math:`10^{-15}` up to high orders (e.g. :literal:`atan` of :math:`3+x` up to the order :const:`60`, :literal:`sinc` and :literal:`sinhc` for constant terms from :math:`10^{-9}` to :math:`100`, :literal:`tanh` and :literal:`coth` up to :math:`19`), and to a few :math:`10^{-14}` for the functions of square roots :literal:`sincosq`, :literal:`sincoshq`, :literal:`sincosmq`, :literal:`sincoshmq` at large constant terms (:math:`|a_0|` from :const:`100` to :const:`1000`), with two limits:

  - :literal:`asinhc` loses relative accuracy on its high-order coefficients for a constant term between about :math:`0.62` and :math:`1.5` in modulus, e.g. a relative error of :math:`3\cdot 10^{-12}` at the order :const:`8` and :math:`2\cdot 10^{-10}` at the order :const:`14` for :math:`0.63+x`, and of :math:`5\cdot 10^{-14}` and :math:`2\cdot 10^{-12}` for :math:`1+x`, while it keeps a few :math:`10^{-15}` for :math:`|a_0| \leq 0.61` and :math:`4\cdot 10^{-14}` for :math:`a_0 \geq 3`.
  - For a *ctpsa* whose constant term lies on a branch cut, e.g. :literal:`asin` and :literal:`acos` of :math:`x+0i` with :math:`|x|>1`, the side of the cut follows the sign of the zero imaginary part, as the C functions :literal:`casin` and :literal:`cacos`, and is the same for all the orders. This sign is not preserved by the negation or by the product by :math:`-1`, e.g. :expr:`-t` of :math:`5+0i` gives :math:`-5+0i` instead of :math:`-5-0i`, so the side of the cut is not guaranteed after such an operation.

Complex Methods
---------------

- :literal:`tpsa.cplx(re, im)` builds a *ctpsa* from two real GTPSA, :literal:`ctpsa:real()`, :literal:`ctpsa:imag()`, :literal:`ctpsa:reim()` and :literal:`ctpsa:conj()` extract the parts, and :literal:`cabs`, :literal:`carg`, :literal:`polar`, :literal:`rect` and :literal:`unit` apply. The *ctpsa* have the methods of the *tpsa*.

Input and Output
----------------

- :literal:`tpsa:print([name], [eps], [nohdr])` and :literal:`tpsa:write([file], [name], [eps], [nohdr])` print the coefficients larger than :var:`eps` (default: :literal:`MAD.option.prteps`), and :literal:`tpsa:read(file)` returns the *tpsa* or *ctpsa* read from :var:`file`.

Operators
=========

The operators apply the truncated power series algebra to the real and complex GTPSA, where the operands can be GTPSA of the same descriptor (an error is raised otherwise), numbers or complex numbers, a real GTPSA being promoted to a complex GTPSA when the other operand is complex. The result has the maximum order of the GTPSA operands. The methods :literal:`unm`, :literal:`add`, :literal:`sub`, :literal:`mul`, :literal:`div`, :literal:`pow`, :literal:`eq`, :literal:`lt` and :literal:`le` are the named versions of the operators, which accept an optional result GTPSA :var:`r_` as last argument.

.. function:: -tpsa

   Return the GTPSA with all its coefficients negated.

.. function:: tpsa + x
              x + tpsa
              tpsa - x
              x - tpsa

   Return the sum or the difference of the GTPSA with :var:`x`, a number, a complex, or a GTPSA. A scalar applies to the constant term only.

.. function:: tpsa * x
              x * tpsa

   Return the product of the GTPSA with :var:`x`, i.e. the coefficients scaled by a scalar, or the truncated product of two GTPSA.

.. function:: tpsa / x
              x / tpsa

   Return the division of the GTPSA by a scalar, the product of a scalar by the inverse of the GTPSA, or the truncated product of the left operand by the inverse of the right GTPSA, which requires a non-zero constant term.

.. function:: tpsa ^ x
              x ^ tpsa

   Return the power of the GTPSA: :math:`t^n` by repeated products for an integer :math:`n`, :math:`t^a` for a non-integer number or a complex :math:`a`, :math:`a^t = e^{t\log a}` for a scalar :math:`a`, and :math:`t_1^{t_2} = e^{t_2\log t_1}` for two GTPSA.

.. function:: tpsa == x
              x == tpsa

   Return :const:`true` if the GTPSA equals :var:`x`: for a scalar, the GTPSA must be a scalar value (no non-constant term) equal to :var:`x`, for a GTPSA, all the coefficients must be equal. The method :literal:`tpsa:eq(x, tol)` compares with the tolerance :var:`tol` (default: :const:`0`). A :const:`nil` operand gives :const:`false`.

.. function:: tpsa < x
              tpsa <= x
              x < tpsa
              x <= tpsa

   Return the comparison of the constant terms of the real GTPSA, or of the constant term and the number :var:`x`. These operators raise an error for complex GTPSA.

The length operator :literal:`#` and the element-wise operators (e.g. :literal:`.*`) are not defined for the GTPSA.

Iterators
=========

.. function:: tpsa:iter([m_,] [i_])
              ipairs(tpsa)

   Return an iterator over the non-zero coefficients of the GTPSA in the order of their indexes, returning the index of the coefficient (as :literal:`get_idx`) and its value, and the *monomial* :var:`m_` filled with the exponents of the coefficient if it is given (a *monomial* or its initial value, e.g. :expr:`'00'`). The optional index :var:`i_` (default: :const:`1`) starts the iteration at this coefficient, i.e. :expr:`t:iter(i)` with a single number starts at the coefficient :literal:`i`.

   Example: :expr:`for _,v in t:iter(m) do print(m:tostring(), v) end`.

Types promotion
===============

The GTPSA operations may involve other data types like real and complex numbers leading to many combinations of types. In order to simplify the descriptions, the generic names :var:`num`, :var:`cpx` and :var:`idx` (indexes) are used for real, complex and integer numbers respectively, and :var:`tpsa` and :var:`ctpsa` for real and complex GTPSA respectively. For example, the sum of a complex number :var:`cpx` and a real GTPSA :var:`tpsa` gives a complex GTPSA :var:`ctpsa`. The case of :var:`idx` means that a :type:`number` will be interpreted as an index and automatically rounded if it does not hold an integer value. The following table summarizes all valid combinations of types for binary operations involving at least one GTPSA type:

=================  ==================  ===============
Left Operand Type  Right Operand Type  Result Type
=================  ==================  ===============
:type:`number`     :type:`tpsa`        :type:`tpsa` 
:type:`tpsa`       :type:`number`      :type:`tpsa`  
:type:`tpsa`       :type:`tpsa`        :type:`tpsa`  
                                       
:type:`number`     :type:`ctpsa`       :type:`ctpsa`
:type:`complex`    :type:`tpsa`        :type:`ctpsa` 
:type:`complex`    :type:`ctpsa`       :type:`ctpsa`
:type:`tpsa`       :type:`complex`     :type:`ctpsa`
:type:`tpsa`       :type:`ctpsa`       :type:`ctpsa`
:type:`ctpsa`      :type:`number`      :type:`ctpsa`  
:type:`ctpsa`      :type:`complex`     :type:`ctpsa`
:type:`ctpsa`      :type:`tpsa`        :type:`ctpsa`  
:type:`ctpsa`      :type:`ctpsa`       :type:`ctpsa`
=================  ==================  ===============

Background
==========

Representation
--------------

A TPSA in the variable :math:`x` of order :math:`n` is the Taylor polynomial of a function :math:`f` at the point :math:`a`,

.. math::
   T_f^n(x;a) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k,

and the coefficients stored in the :type:`tpsa` and :type:`ctpsa` objects are :math:`f^{(k)}(a)/k!`. For :math:`\nu` variables :math:`X` at the point :math:`A`,

.. math::
   T_f^n(X;A) = \sum_{|\vec{m}|\leq n} \frac{1}{m_1!\,m_2!\cdots m_\nu!}\,\frac{\partial^{|\vec{m}|} f}{\partial X^{\vec{m}}}\bigg\rvert_{A} (X-A)^{\vec{m}},

with :math:`\vec{m}` the exponents of the monomial and :math:`|\vec{m}|` its order. Hence a derivative, e.g. a chromaticity of order 2 or an anharmonicity, is the coefficient multiplied by the factorials :math:`m_1!\,m_2!\cdots m_\nu!`. MAD-NG supports thousands of variables and parameters, each with its own order, up to the total order 170.

The coefficients are computed by `automatic differentiation <https://en.wikipedia.org/wiki/Automatic_differentiation>`_: each operation and each function applies the chain rule to the coefficients, without finite difference nor symbolic expression. They are exact to the rounding, which grows with the order for the series with large terms of alternating signs.

Approximation
-------------

The coefficients up to the order :math:`n` contain no truncation error. An approximation appears only when the polynomial is evaluated away from its point, with the remainder of Lagrange

.. math::
   f(a+h) - T_f^n(a+h;a) = \frac{f^{(n+1)}(\xi)}{(n+1)!}\,h^{n+1}

for some :math:`\xi` between :math:`a` and :math:`a+h`, i.e. the polynomial at :math:`a` evaluated at :math:`a+h` differs from the polynomial at :math:`a+h`. In practice, the truncation is estimated by comparing the results of two orders.

Application to the tracking
---------------------------

The commands :var:`track`, :var:`cofind` and :var:`twiss` apply the equations of motion of each element, i.e. the functions used for the particles, to the TPSA of the damap. They never compute a map of an element to compose it with the next one, and never evaluate a polynomial away from the orbit. Hence the orbit of a damap is the orbit of the particle, and its derivatives are exact to the order of the damap around this orbit, with the feed-down of the misalignments and of the orbit. The truncation error of the maps appears in the operations that compose maps, i.e. in the nonlinear normal forms, which give exact coefficients up to the orders listed in :ref:`Orders of the Map <sec.nform.orders>`.

The composition of truncated maps computed on a reference orbit, as in matrix codes, has two errors instead: the higher orders that feed down to the lower ones at a non-zero orbit are lost, and the composition of the truncated maps is not associative. E.g. MAD-X computes the maps of the elements at order 2 at the zero orbit and translates their first order to the orbit with the second order [#f1]_.

Performance
-----------

In principle, TPSAs should have equivalent performance to matrix/tensors for low orders and small number of variables, perhaps slightly slower at order 1 or 2 as the management of these data structures involves complex code and additional memory allocations. But from order 3 and higher, GTPSA-based codes outperform matrix/tensor codes because the number of coefficients remains much smaller as shown in :numref:`fig.tpsa.size`, :numref:`fig.tensor.size` and :numref:`fig.matrix.size`, and the complexity of the elementary operations (resp. multiplication) depends linearly (resp. quadratically) on the size of these data structures.

.. _fig.tpsa.size:
.. figure:: fig/tpsa-sizes.png
   :figwidth: 85%
   :align: center

   Number of coefficients in TPSAs for maps with :math:`\nu` variables at order :math:`n` is :math:`\nu {\scriptstyle\begin{pmatrix} n+\nu \\[-1ex] \nu \end{pmatrix}} = \frac{(n+\nu)!}{n!(\nu-1)!}`.

.. _fig.tensor.size:
.. figure:: fig/tensor-sizes.png
   :figwidth: 85%
   :align: center

   Number of coefficients in tensors for maps with :math:`\nu` variables at order :math:`n` is :math:`\sum_{k=0}^n \nu^{k+1} = \frac{\nu(\nu^{n+1}-1)}{\nu-1}`.

.. _fig.matrix.size:
.. figure:: fig/matrix-sizes.png
   :figwidth: 98%
   :align: center

   Number of coefficients in matrices for maps with :math:`\nu` variables at order :math:`n` is :math:`\nu (1+n)^{\nu}`.

Multiplication could be improved further by using multidimensional FFTs on the matrix representation to take advantage of the complexity :math:`{\cal O}(n_m \log n_m)` compared to the complexity :math:`{\cal O}(n_p^2)` for multivariate polynomials. But as we can see in :numref:`fig.tpsa.size` and :numref:`fig.matrix.size`, the number of coefficients :math:`n_m` and :math:`n_p` to be considered respectively in the complexity formula is not the same! The ratio of the number of operations required by the two approaches is expressed in the table :numref:`fig.tpsa_matrix.ratio`, where a number less than 1 means that multivariate polynomial multiplication involves more operations than multi-dimensional FFTs on (much larger) matrices. The yellow and green cells indicate where the FFT method might be faster, taking into account the three FFTs and a rough estimate of the extra operations needed to copy the GTPSAs to the intermediate large matrices back and forth, and to perform the complex multiplication in the frequency domain in :math:`{\cal O}(n_m)`. However, these operations are highly dependent on the efficiency of the CPU and memory in performing high bandwidth cache transactions. Given that our use cases mainly involve 6 or more variables, and given the exponential growth in matrix sizes with the number of variables :math:`\nu`, only green cells *could be suitable* to benefit from the FFT approach, knowing that matrices with 7 variables at 12th order use 0.5GB of memory each...

.. _fig.tpsa_matrix.ratio:
.. figure:: fig/tpsa_matrix-mul_op_ratio.png
   :figwidth: 81%
   :align: center

   Ratio of elementary operations between :math:`\nu`-dimensional matrix multiplication using FFTs in :math:`3 n_m (2+\log n_m)` versus multivariate polynomial multiplication in :math:`n_p^2`.

Verified properties
===================

The functions of the GTPSA were checked at order 12 for one variable around :math:`a=0.7`. The comparison is against the analytic Taylor coefficients, and against identities whose result is known. All the differences are rounding errors relative to the size of the coefficients of order 12, e.g. :math:`1/(12\cdot 0.7^{12}) = 6` for :func:`log`:

- **Analytic coefficients:** :func:`exp` (:math:`e^a/n!`) to :math:`4\cdot 10^{-19}`, :func:`log` to :math:`5\cdot 10^{-15}` and :func:`sin` to :math:`3\cdot 10^{-23}`.
- **Identities:** :math:`\sin^2+\cos^2=1` and :math:`\cosh^2-\sinh^2=1` to :math:`1.4\cdot 10^{-17}`, :math:`\sqrt{x}^2=x` to :math:`2.2\cdot 10^{-16}`, :math:`x\cdot(1/x)=1` to :math:`4.4\cdot 10^{-16}`, :math:`e^{\log x}=x` to :math:`2.8\cdot 10^{-15}`, :math:`\text{atanh}(\tanh x)=x` to :math:`5\cdot 10^{-15}`, :math:`\arcsin(\sin x)=x` to :math:`1.8\cdot 10^{-14}` and :math:`\arctan(\tan x)=x` to :math:`1.6\cdot 10^{-13}`, the last ones growing with the coefficients of the composed functions.

References
==========

.. [GTPSA] L. Deniau, and C. I. Tomoiaga, *"Generalised Truncated Power Series Algebra for Fast Particle Accelerator Transport Maps"*, IPAC2015 Richmond, USA, 2015.

.. rubric:: Footnotes

.. [#f1] The drift element will be expanded around the orbit if the newly added 'exact' option is specified to the Twiss command.
