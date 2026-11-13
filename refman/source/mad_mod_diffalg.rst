.. index::
   Differential algebra
   Taylor Series
   Generalized Truncated Power Series Algebra, GTPSA

********************
Differential Algebra
********************

This chapter describes real :type:`tpsa` and complex :type:`ctpsa` objects as supported by MAD-NG. The module for the `Generalized Truncated Power Series Algebra <https://accelconf.web.cern.ch/ipac2015/papers/mopje039.pdf>`_ [GTPSA]_ that represents parametric multivariate truncated `Taylor series <https://en.wikipedia.org/wiki/Taylor_series>`_ is not exposed, only the contructors are visible from the :mod:`MAD` environment and thus, GTPSAs are handled directly by their methods or by the generic functions of the same name from the module :mod:`MAD.gmath`.

Introduction
============

TPSAs are numerical objects representing :math:`n`-th degrees Taylor polynomial approximation of some functions :math:`f(x)` about :math:`x=a`. They are a powerful differential algebra tool for solving physics problems described by differential equations and for `perturbation theory <https://en.wikipedia.org/wiki/Perturbation_theory>`_, but also for estimating uncertainties, modelling multidimensional distributions or calculating multivariate derivatives for optimization. There are often misunderstandings about their accuracy and limitations, so it is useful to clarify some of these aspects.

To begin with, TPSAs represent multivariate Taylor series truncated at order :math:`n`, and thus behave like :math:`n`-th degrees multivariate polynomials with coefficients in :math:`\mathbb{R}` or :math:`\mathbb{C}`. MAD-NG supports GTPSAs with thousands of variables and/or parameters of arbitrary order each, up to a maximum total order of 63, but Taylor series with alternating signs in their coefficients can quickly be subject to numerical instabilities and `catastrophic cancellation <https://en.wikipedia.org/wiki/Catastrophic_cancellation>`_ as orders increase.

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

So when TPSAs do introduce appromixation errors? When they are used as *interpolation functions* to approximate by substitution or perturbation, values at positions :math:`a+h` away from their initial evaluation point :math:`a`:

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

Users may be tempted to compute or compose elements maps to model whole elements or even large lattice sections before applying them to some input differential maps in order to speed up tracking or parallelise computations. But this approach leads to the two types of approximations that we have just explained: the resulting map is not only truncated, thus loosing local feed-down effects implied by e.g. a translation from orbit :math:`x` to :math:`x+h(s)` along the path :math:`s` or equivalently by the misalignment of the elements, but the derivatives are also approximated for each particle orbit by the global composition calculated on a nearby orbit, typically the zero orbit like in MAD-X. So as the addition of floating point numbers is not associative, the composition of truncated maps is not associative too.

The following equations show the successive refinement of the type of calculations performed by the tracking codes, starting from the worst but common approximations at the top-left to the more general and accurate functional application without approximation or expansion at the bottom-right, as computed by MAD-NG:

.. math::
   ({\mathcal M}_n \circ \cdots \circ {\mathcal M}_2 \circ {\mathcal M}_1) (X_0)
     &\ne {\mathcal M}_n( \cdots ({\mathcal M}_2({\mathcal M}_1 (X_0)))\cdots) \\
     &\ne \widetilde{\mathcal M}_n(\cdots (\widetilde{\mathcal M}_2 (\widetilde{\mathcal M}_1 (X_0)))\cdots) \\
     &\ne {\cal F}_n(\cdots ({\cal F}_2 ({\cal F}_1 (X_0)))\cdots) 

where :math:`{\mathcal M}_i` is the :math:`i`-th map computed for some *a priori* input map (e.g. identity map), :math:`\widetilde{\mathcal M}_i` is the :math:`i`-th map computed at the input map :math:`X_{i-1}` which still implies some intermediate expansion and order limitations due to the use of per-order explicit equations, and finally :math:`{\mathcal F}_i` is the functional application of the full-fledged physics of the :math:`i`-th map to the input map :math:`X_{i-1}` without any intermediate expansion, composition or order limitation. The drawback is that the functional approach can only be achieved with TPSAs, whereas the previous alternatives can be realised with explicit equations, but remain very complicated for non-linear orders, or even inaccessible.

Some codes use a hybrid scheme, such as MAD-X which uses the top-left approximation to represent the concatenated maps of an element at the zero orbit *a priori* [#f1]_, and uses the second order of this map to translate its first order onto the orbit *a posteriori*, thus reducing the approximation made for very small orbits where one order is sufficient.

However, although MAD-NG only performs functional map applications (last right equation above) and never compute element maps or uses TPSAs as interpolation functions, it could be prone to small truncation errors during the computation of the non-linear normal forms which involves the composition of many orbitless maps, potentially breaking symplecticity of the resulting transformation for the last order.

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

Multiplication could be improved further by using multidimensional FFTs on the matrix representation to take advantage of the complexity :math:`{\cal O}(n_m \log n_m)` compared to the complexity :math:`{\cal O}(n_p^2)` for multivariate polynomials. But as we can see in :numref:`fig.tpsa.size` and :numref:`fig.matrix.size`, the number of coefficients :math:`n_m` and :math:`n_p` to be considered respectively in the complexity formula is not the same! The ratio of the number of operations required by the two approaches is expressed in the table :numref:`fig.tpsa_matrix.ratio`, where a number less than 1 means that multivariate polynomial multiplication involves more operations than multi-dimensional FFTs on (much larger) matrices. The yellow and green cells indicate where the FFT method might be faster, taking into account the three FFTs and a rough estimate of the extra operations needed to copy the GTPSAs to the intermediate large matrices back and forth, and to perform the complex multiplication in the frequency domain in :math:`{\cal O}(n_m)`. However, these operations are highly dependent on the efficiency of the CPU and memory in performing high bandwith cache transactions. Given that our use cases mainly involve 6 or more variables, and given the exponential growth in matrix sizes with the number of variables :math:`\nu`, only green cells *could be suitable* to benefit from the FFT approach, knowning that matrices with 7 variables at 12th order use 0.5GB of memory each...

.. _fig.tpsa_matrix.ratio:
.. figure:: fig/tpsa_matrix-mul_op_ratio.png
   :figwidth: 81%
   :align: center

   Ratio of elementary operations between :math:`\nu`-dimentional matrix multiplication using FFTs in :math:`3 n_m (2+\log n_m)` versus multivariate polynomial multiplication in :math:`n_p^2`.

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

   Return a real or complex GTPSA filled with zeros. If the GTPSA descriptor :var:`td` is omitted, the current descriptor is used, see :func:`gtpsad`. If :var:`mo` is omitted, the maximum order of the descriptor is used. 

.. function:: gtpsad (nv_, mo_, np_, po_, no_)
              gtpsad ({nv=, mo=, np=, po=, no=})

   Return a descriptor suitable for creating and using real or complex GTPSA with the structure defined by the arguments where:

   - :var:`nv` defines the number of variables.

   - :var:`mo` defines the maximum order of variables.

   - :var:`np` defines the number of parameters.

   - :var:`po` defines the maximum order of parameters, and it must be lower than :var:`mo`.

   - :var:`no` defines the maximum order of variables and parameters individually. The list must define :var:`nv+np` :math:`\leq 100000` orders.

   The returned descriptor is automatically set as the new default descriptor used to create GTPSA when :var:`td` is not supplied to :func:`tpsa` and :func:`ctpsa`. It is also saved in a list of registered descriptors to be returned by :func:`gtpsad` when the same structure is requested multiple times, i.e. descriptors are unique for a given input.

   Default: :expr:`nv=6`, :expr:`mo=1`, :expr:`np=0`, :expr:`po=1`, :expr:`no=nil`

.. function:: gtpsad_del (td_)

   Destroy the descriptor :var:`td`, assuming that there are no more GTPSAs belonging to that descriptor in memory. If :var:`td` is omitted, all registered descriptors will be destroyed. *It is the user's responsibility to ensure that this constraint is satisfied, as MAD-NG does not keep track of created GTPSAs*. Using GTPSA belonging to released descriptors results in undefined behavior, most likely a "segmentation fault".

   In principle, very few descriptors are created during a run. MAD-NG can handle up to 100 different descriptors at a time. Therefore, a common policy is to never release descriptors, or to release them all before exiting the process, e.g. to detect memory leaks.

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

Sizes and Indexing
------------------

Getters and Setters
-------------------

Cloning
-------

.. function:: tpsa:copy (r_)

   Return a GTPSA or :var:`r` filled with a copy of the real or complex GTPSA :var:`tpsa`.

.. function:: tpsa:same (v_, mo_)

   Return a GTPSA with elements of the type of :var:`v` and with :var:`mo` maximum order. Default: :expr:`v_ = tpsa:get0()`, :expr:`mo_ = tpsa.mo`.

Operator-like Methods
---------------------

Special Methods
---------------

Input and Output
----------------

Operators
=========

.. function:: #tpsa

   Return the size of the real or complex GTPSA :var:`tpsa`, i.e. the number of coefficients stored.

.. function:: -tpsa

   Return a real or complex GTPSA resulting from the unary minus applied individually to all elements of the GTPSA :var:`tpsa`.

.. function:: num + tpsa
              tpsa + num
              tpsa + tpsa2

   Return a :type:`matrix` resulting from the sum of the left and right operands that must have compatible sizes. If one of the operand is a scalar, the operator will be applied individually to all elements of the matrix.

.. function:: num + ctpsa
              cpx + tpsa
              cpx + ctpsa
              tpsa + cpx
              tpsa + ctpsa
              ctpsa + num
              ctpsa + cpx
              ctpsa + tpsa
              ctpsa + ctpsa2

   Return a :type:`cmatrix` resulting from the sum of the left and right operands that must have compatible sizes. If one of the operand is a scalar, the operator will be applied individually to all elements of the matrix.

.. function:: num - tpsa
              tpsa - num
              tpsa - tpsa2

   Return a :type:`matrix` resulting from the difference of the left and right operands that must have compatible sizes. If one of the operand is a scalar, the operator will be applied individually to all elements of the matrix.

.. function:: num - ctpsa
              cpx - tpsa
              cpx - ctpsa
              tpsa - cpx
              tpsa - ctpsa
              ctpsa - num
              ctpsa - cpx
              ctpsa - tpsa
              ctpsa - ctpsa2

   Return a :type:`cmatrix` resulting from the difference of the left and right operands that must have compatible sizes. If one of the operand is a scalar, the operator will be applied individually to all elements of the matrix.

.. function:: num * tpsa
              tpsa * num
              tpsa * tpsa2

   Return a :type:`matrix` resulting from the product of the left and right operands that must have compatible sizes. If one of the operand is a scalar, the operator will be applied individually to all elements of the matrix. If the two operands are matrices, the mathematical `matrix multiplication <https://en.wikipedia.org/wiki/Matrix_multiplication>`_ is performed.

.. function:: num * ctpsa
              cpx * tpsa
              cpx * ctpsa
              tpsa * cpx
              tpsa * ctpsa
              ctpsa * num
              ctpsa * cpx
              ctpsa * tpsa
              ctpsa * ctpsa2

   Return a :type:`cmatrix` resulting from the product of the left and right operands that must have compatible sizes. If one of the operand is a scalar, the operator will be applied individually to all elements of the matrix. If the two operands are matrices, the mathematical `matrix multiplication <https://en.wikipedia.org/wiki/Matrix_multiplication>`_ is performed.

.. function:: num / tpsa
              tpsa / num
              tpsa / tpsa2

   Return a :type:`matrix` resulting from the division of the left and right operands that must have compatible sizes. If the right operand is a scalar, the operator will be applied individually to all elements of the matrix. If the left operand is a scalar the operation :expr:`x/Y` is converted to :expr:`x (I/Y)` where :var:`I` is the identity matrix with compatible sizes. If the right operand is a matrix, the operation :expr:`X/Y` is performed using a system solver based on LU, QR or LQ factorisation depending on the shape of the system. 

.. function:: num / ctpsa
              cpx / tpsa
              cpx / ctpsa
              tpsa / cpx
              tpsa / ctpsa
              ctpsa / num
              ctpsa / cpx
              ctpsa / tpsa
              ctpsa / ctpsa2

   Return a :type:`cmatrix` resulting from the division of the left and right operands that must have compatible sizes. If the right operand is a scalar, the operator will be applied individually to all elements of the matrix. If the left operand is a scalar the operation :expr:`x/Y` is converted to :expr:`x (I/Y)` where :var:`I` is the identity matrix with compatible sizes. If the right operand is a matrix, the operation :expr:`X/Y` is performed using a system solver based on LU, QR or LQ factorisation depending on the shape of the system.

.. function:: num ^ tpsa
              tpsa ^ num
              tpsa ^ tpsa2

   Return a :type:`matrix` or :type:`cmatrix` resulting from :var:`n` products of the square input matrix by itself. If :var:`n` is negative, the inverse of the matrix is used for the product.

.. function:: num ^ ctpsa
              cpx ^ tpsa
              cpx ^ ctpsa
              tpsa ^ cpx
              tpsa ^ ctpsa
              ctpsa ^ num
              ctpsa ^ cpx
              ctpsa ^ tpsa
              ctpsa ^ ctpsa2

   Return a :type:`matrix` or :type:`cmatrix` resulting from :var:`n` products of the square input matrix by itself. If :var:`n` is negative, the inverse of the matrix is used for the product.

.. function:: num == tpsa
              num == ctpsa
              cpx == tpsa
              cpx == ctpsa            
              tpsa == num
              tpsa == cpx
              tpsa == tpsa2
              tpsa == ctpsa
              ctpsa == num
              ctpsa == cpx
              ctpsa == tpsa
              ctpsa == ctpsa2

   Return :const:`false` if the left and right operands have incompatible sizes or if any element differ in a one-to-one comparison, :const:`true` otherwise. If one of the operand is a scalar, the operator will be applied individually to all elements of the matrix.

.. function:: num < tpsa
              num <= tpsa
              tpsa < num
              tpsa <= num
              tpsa < tpsa2
              tpsa <= tpsa2

   Return :const:`false` if the left and right operands have incompatible sizes or if any element differ in a one-to-one comparison, :const:`true` otherwise. If one of the operand is a scalar, the operator will be applied individually to all elements of the matrix.

Iterators
=========

.. TODO: cycle

References
==========

.. [GTPSA] L. Deniau, and C. I. Tomoiaga, *"Generalised Truncated Power Series Algebra for Fast Particle Accelerator Transport Maps"*, IPAC2015 Richmond, USA, 2015.

.. rubric:: Footnotes

.. [#f1] The drift element will be expanded around the orbit if the newly added 'exact' option is specified to the Twiss command.
