.. index::
   Differential algebra
   Taylor Series
   Generalized Truncated Power Series Algebra, GTPSA

********************
Differential Algebra
********************

This chapter describes real :type:`tpsa` and complex :type:`ctpsa` objects as supported by MAD-NG. The module for the `Generalized Truncated Power Series Algebra <https://accelconf.web.cern.ch/ipac2015/papers/mopje039.pdf>`_ [GTPSA]_ that represents parametric multivariate truncated `Taylor series <https://en.wikipedia.org/wiki/Taylor_series>`_ is not exposed, only the constructors are visible from the :mod:`MAD` environment and thus, GTPSAs are handled directly by their methods or by the generic functions of the same name from the module :mod:`MAD.gmath`.

Introduction
============

TPSAs are numerical objects representing :math:`n`-th degrees Taylor polynomial approximation of some functions :math:`f(x)` about :math:`x=a`. They are a powerful differential algebra tool for solving physics problems described by differential equations and for `perturbation theory <https://en.wikipedia.org/wiki/Perturbation_theory>`_, but also for estimating uncertainties, modelling multidimensional distributions or calculating multivariate derivatives for optimization. There are often misunderstandings about their accuracy and limitations, so it is useful to clarify some of these aspects.

To begin with, TPSAs represent multivariate Taylor series truncated at order :math:`n`, and thus behave like :math:`n`-th degrees multivariate polynomials with coefficients in :math:`\mathbb{R}` or :math:`\mathbb{C}`. MAD-NG supports GTPSAs with thousands of variables and/or parameters of arbitrary order each, up to a maximum total order of 170, but Taylor series with alternating signs in their coefficients can quickly be subject to numerical instabilities and `catastrophic cancellation <https://en.wikipedia.org/wiki/Catastrophic_cancellation>`_ as orders increase.

Other methods are not better and suffer from the same problem and more, such as symbolic differentiation, which can lead to inefficient code due to the size of the analytical expressions, or numerical differentiation, which can introduce round-off errors in the discretisation process and cancellation. Both classical methods are more problematic when computing high order derivatives, where complexity and errors increase.

Representation
--------------

A TPSA in the variable :math:`x` at order :math:`n` in the neighbourhood of the point :math:`a` in the domain of the function :math:`f`, noted :math:`T_f^n(x;a)`, has the following representation:

.. math::
   T_f^n(x;a) &= f(a) + f'(a) (x-a) + \frac{f''(a)}{2!} (x-a)^2 + \dots + \frac{f^{(n)}(a)}{n!} (x-a)^n \\
   &= \sum_{k=0}^{n} \frac{f_{a}^{(k)}}{k!}(x-a)^k

where the terms :math:`\frac{f_{a}^{(k)}}{k!}` are the coefficients stored in the :type:`tpsa` and :type:`ctpsa` objects.

The calculation of these coefficients uses a technique known as `automatic differentiation <https://en.wikipedia.org/wiki/Automatic_differentiation>`_ (AD) which operates as polynomials over the augmented (differential) algebra of `dual number <https://en.wikipedia.org/wiki/Dual_number>`_, *without any approximation*, being exact to numerical precision.

The validity of the polynomial representation :math:`T_f^n(x;a)` for the real or complex `analytic function <https://en.wikipedia.org/wiki/Analytic_function>`_ :math:`f` is characterized by the convergence of the remainder when the order :math:`n` goes to infinity:

.. math::
   \lim_{n \rightarrow \infty} R_f^n(x ; a) = \lim_{n \rightarrow \infty} f_a(x) - T_f^n(x ; a) = 0

and the `radius of convergence <https://en.wikipedia.org/wiki/Radius_of_convergence>`_ :math:`h` of :math:`T_f^n(x;a)` nearby the point :math:`a` is given by:

.. math::
   \min_{h>0} \lim_{n \rightarrow \infty} R_f^n(x\pm h ; a) \neq 0.

By using the `mean value theorem <https://en.wikipedia.org/wiki/Mean_value_theorem>`_ recursively we can derive the explicit mean-value form of the remainder:

.. math::
   R_f^n(x ; a) = \frac{f^{(n+1)}_a(\xi)}{(n+1)!} (x-a)^{n+1}

for some :math:`\xi` strictly between :math:`x` and :math:`a`, leading to the mean-value form of the `Taylor's theorem <https://en.wikipedia.org/wiki/Taylor%27s_theorem>`_:

.. math::
   f_a(x) = T_f^n(x ; a) + R_f^n(x ; a) = \sum_{k=0}^{n} \frac{f_{a}^{(k)}}{k!}(x-a)^k + \frac{f^{(n+1)}_a(\xi)}{(n+1)!} (x-a)^{n+1}

Note that a large radius of convergence does not necessarily mean rapid convergence of the Taylor series to the function, although there is a relationship between the rate of convergence, the function :math:`f`, the point :math:`a` and the length :math:`h`. Nevertheless, Taylor series are known to be slow to converge in most cases for numerical applications, except in some cases where appropriate range reduction or `convergence acceleration <https://en.wikipedia.org/wiki/Series_acceleration>`_ methods give good results. Thus, Taylor series should not be used as interpolation functions when better formulas exist for this purpose, see for example fixed-point or `minmax <https://en.wikipedia.org/wiki/Minimax_approximation_algorithm>`_ algorithms. But in our case, Taylor series are never used as interpolation functions and this point is therefore secondary.

In our practice, a truncation error is always present due to the truncated nature of the TPSA at order :math:`n`, but it is rarely calculated analytically for complex systems as it can be estimated by comparing the calculations at high and low orders, and determining the lowest order for which the result is sufficiently stable.

By extension, a TPSA in the two variables :math:`x` and :math:`y` at order 2 in the neighbourhood of the point :math:`(a,b)` in the domain of the function :math:`f`, noted :math:`T_f^2(x,y;a,b)`, has the following representation:

.. math::
   T_f^2(x,y;a,b) = f(a,b) + &\left(\frac{\partial f}{\partial x}\bigg\rvert_{(a,b)}\!\!\!\!\!\!\!(x-a) + \frac{\partial f}{\partial y}\bigg\rvert_{(a,b)}\!\!\!\!\!\!\!(y-b)\right) \\
   + \frac{1}{2!} &\left(\frac{\partial^2 f}{\partial x^2}\bigg\rvert_{(a,b)}\!\!\!\!\!\!\!(x-a)^2 
                   + 2\frac{\partial^2 f}{\partial x\partial y}\bigg\rvert_{(a,b)}\!\!\!\!\!\!\!(x-a)(y-b)
                   + \frac{\partial^2 f}{\partial y^2}\bigg\rvert_{(a,b)}\!\!\!\!\!\!\!(y-b)^2\right)

where the large brackets are grouping the terms in `homogeneous polynomials <https://en.wikipedia.org/wiki/Homogeneous_polynomial>`_, as stored in the :type:`tpsa` and :type:`ctpsa` objects. The central term of the second order :math:`2\frac{\partial^2 f}{\partial x\partial y}` emphasises the reason why the function :math:`f` must be analytic and independent of the integration path as it implies :math:`\frac{\partial^2 f}{\partial x\partial y} = \frac{\partial^2 f}{\partial y\partial x}` and stores the value (scaled by :math:`\frac{1}{2}`) as the coefficient of the monomial :math:`x^1 y^1`. This is an important consideration to keep in mind regarding GTPSA, but it is not a practical limitation due to the `conservative nature <https://en.wikipedia.org/wiki/Conservative_vector_field>`_ of our applications described by `Hamiltonian vector fields <https://en.wikipedia.org/wiki/Hamiltonian_vector_field>`_.

The generalization to a TPSA of :math:`\nu` variables :math:`X` at order :math:`n` nearby the point :math:`A` in the :math:`\nu`-dimensional domain of the function :math:`f`, noted :math:`T_f^n(X;A)`, has the following representation:

.. math::
   T_f^n(X;A) = \sum_{k=0}^n \frac{f_{A}^{(k)}}{k!}(X;A)^k = \sum_{k=0}^n \frac{1}{k!} \sum_{|\vec{m}|=k} \begin{pmatrix}k \\ \vec{m}\end{pmatrix} \frac{\partial^k f}{\partial X^{\vec{m}}}\bigg\rvert_{A}\!\!(X;A)^{\vec{m}}

where the term :math:`\begin{pmatrix}k \\ \vec{m}\end{pmatrix} = \frac{k!}{c_1!\,c_2!..c_{\nu}!}` is the `multinomial coefficient <https://en.wikipedia.org/wiki/Multinomial_theorem>`_ with :math:`\vec{m}` the vector of :math:`\nu` variables orders :math:`c_i, i=1..\nu` in the monomial and :math:`|\vec{m}| = \sum_i c_i` its total order. Again, we may mention that each term :math:`\frac{1}{k!} \begin{pmatrix}k \\ \vec{m}\end{pmatrix} \frac{\partial^k f}{\partial X^{\vec{m}}}\bigg\rvert_{A}` corresponds strictly to a coefficient stored in the :type:`tpsa` and :type:`ctpsa` objects.

An important point to mention here is related to the *multinomial coefficient* and its relevance when computing physical quantities such as high order anharmonicities, e.g. chromaticities. When the quantity sought corresponds to the derivative of the function :math:`f^{(k)}_A`, the coefficient must be multiplied by :math:`c_1!\,c_2!\,..c_{\nu}!` in order to obtain the correct value.

Approximation
-------------

As already said, the TPSAs themselves do not perform approximations for orders :math:`0\,..n` and the Taylor's theorem gives an explicit form of the remainder for the truncation error of higher orders, while all derivatives are computed to machine precision using AD. AD relies on the fact that any computer program can execute a sequence of elementary arithmetic operations and functions, and apply the chain rule to them repeatedly to automatically compute the exact derivatives.

So when do TPSAs introduce approximation errors? When they are used as *interpolation functions* to approximate by substitution or perturbation, values at positions :math:`a+h` away from their initial evaluation point :math:`a`:

.. math::
   T_f^n(x+h;a) = \sum_{k=0}^{n} \frac{f_{a}^{(k)}}{k!} (x-a+h)^k 
               \quad \ne \quad
                  \sum_{k=0}^{n} \frac{f_{a+h}^{(k)}}{k!} (x-a-h)^k = T_f^n(x;a+h)

where the approximation error at order :math:`k` is given by:

.. math::
   \left|f^{(k)}_{a+h} - f^{(k)}_a\right| = \frac{1}{|2h|} \left|\frac{\text{d}^k T_f^n(x;a+h)}{\text{d} x^k} - \frac{\text{d}^k T_f^n(x+h;a)}{\text{d} x^k}\right| + {\cal O}(k+1)

In summary, operations and functions on TPSAs are exact while TPSAs used as functions lead to approximations even within the radius of convergence, unlike infinite Taylor series. MAD-NG never uses TPSAs as interpolation functions, but of course the module does provide users with methods for interpolating functions.

Application
-----------

MAD-NG is a tracking code that never composes elements maps during tracking, but performs a *functional application* of elements physics to user-defined input differential maps modelled as sets of TPSAs (one per variable). Tracking particles orbits is a specific case where the "differential" maps are of order 0, i.e. they contain only the scalar part of the maps and no derivatives. Therefore, TPSAs must also behave as scalars in polymorphic codes like MAD-NG, so that the same equations of motion can be applied by the same functions to particle orbits and differential maps. Thus, the :var:`track` command, and by extension the :var:`cofind` (closed orbit search) and :var:`twiss` commands, never use TPSAs as interpolation functions and the results are as accurate as for tracking particles orbits. In particular, it preserves the symplectic structure of the phase space if the applied elements maps are themselves `symplectic maps <https://en.wikipedia.org/wiki/Symplectomorphism>`_.

Users may be tempted to compute or compose elements maps to model whole elements or even large lattice sections before applying them to some input differential maps in order to speed up tracking or parallelise computations. But this approach leads to the two types of approximations that we have just explained: the resulting map is not only truncated, thus losing local feed-down effects implied by e.g. a translation from orbit :math:`x` to :math:`x+h(s)` along the path :math:`s` or equivalently by the misalignment of the elements, but the derivatives are also approximated for each particle orbit by the global composition calculated on a nearby orbit, typically the zero orbit like in MAD-X. So as the addition of floating point numbers is not associative, the composition of truncated maps is not associative too.

The following equations show the successive refinement of the type of calculations performed by the tracking codes, starting from the worst but common approximations at the top-left to the more general and accurate functional application without approximation or expansion at the bottom-right, as computed by MAD-NG:

.. math::
   ({\mathcal M}_n \circ \cdots \circ {\mathcal M}_2 \circ {\mathcal M}_1) (X_0)
     &\ne {\mathcal M}_n( \cdots ({\mathcal M}_2({\mathcal M}_1 (X_0)))\cdots) \\
     &\ne \widetilde{\mathcal M}_n(\cdots (\widetilde{\mathcal M}_2 (\widetilde{\mathcal M}_1 (X_0)))\cdots) \\
     &\ne {\cal F}_n(\cdots ({\cal F}_2 ({\cal F}_1 (X_0)))\cdots) 

where :math:`{\mathcal M}_i` is the :math:`i`-th map computed for some *a priori* input map (e.g. identity map), :math:`\widetilde{\mathcal M}_i` is the :math:`i`-th map computed at the input map :math:`X_{i-1}` which still implies some intermediate expansion and order limitations due to the use of per-order explicit equations, and finally :math:`{\mathcal F}_i` is the functional application of the full-fledged physics of the :math:`i`-th map to the input map :math:`X_{i-1}` without any intermediate expansion, composition or order limitation. The drawback is that the functional approach can only be achieved with TPSAs, whereas the previous alternatives can be realised with explicit equations, but remain very complicated for non-linear orders, or even inaccessible.

Some codes use a hybrid scheme, such as MAD-X which uses the top-left approximation to represent the concatenated maps of an element at the zero orbit *a priori* [#f1]_, and uses the second order of this map to translate its first order onto the orbit *a posteriori*, thus reducing the approximation made for very small orbits where one order is sufficient.

However, although MAD-NG only performs functional map applications (last right equation above) and never computes element maps or uses TPSAs as interpolation functions, it could be prone to small truncation errors during the computation of the non-linear normal forms which involves the composition of many orbitless maps, potentially breaking symplecticity of the resulting transformation for the last order.

The modelling of multidimensional beam distributions is also possible with TPSAs, such as when a linear phase space description is provided as initial conditions to the :var:`twiss` command through, e.g. a :var:`beta0` block or, even better, a complete high-order map. Extending the description of the initial phase space with high-order maps allows complex non-linear phase spaces to be modelled and their transformations along the lattice to be scrutinized and analysed.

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

- :literal:`tpsa:nv()`, :literal:`tpsa:np()`, :literal:`tpsa:maxord()` and :literal:`tpsa:maxlen()` return the number of variables, the number of parameters, the maximum order and the number of coefficients of the descriptor.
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
- :literal:`tpsa:iter([m], [i])` iterates over the non-zero coefficients, e.g. :expr:`for i,c,m in t:iter(m) do ... end`, where :literal:`i` is the index of the coefficient (from :const:`1`, as :literal:`get_idx`), :literal:`c` the coefficient and :literal:`m` the monomial filled when given.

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
- :literal:`tpsa:abs([r_])` returns :math:`|x|` as :math:`x` or :math:`-x` following the sign of the constant term (including :math:`-0`), :literal:`tpsa:norm()` returns the sum of the absolute values of the coefficients, :literal:`tpsa:dif(t2)` their relative difference with :var:`t2`, and :literal:`tpsa:divc(t2, [r_], [tol])` the division with a check of the constant term.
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

- :literal:`tpsa:print([name], [eps], [nohdr])` and :literal:`tpsa:write(file, [name], [eps])` print the coefficients larger than :var:`eps` (default: :literal:`MAD.option.prteps`), and :literal:`tpsa:read(file)` returns the *tpsa* or *ctpsa* read from :var:`file`.

Examples
--------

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

   Return an iterator over the non-zero coefficients of the GTPSA in the order of their indexes, returning the index of the coefficient (as :literal:`get_idx`) and its value, and the *monomial* :var:`m_` filled with the exponents of the coefficient if it is given (a *monomial* or its size). The optional index :var:`i_` (default: :const:`1`) starts the iteration at this coefficient.

   Example: :expr:`for _,v in t:iter(m) do print(m:tostring(), v) end`.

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
