.. index::
   Complex numbers

***************
Complex Numbers
***************

This chapter describes the :type:`complex` numbers as supported by MAD-NG. The module for `Complex numbers <https://en.wikipedia.org/wiki/Complex_number>`_ is not exposed, only the constructors are visible from the :mod:`MAD` environment and thus, complex numbers are handled directly by their methods or by the generic functions of the same name from the module :mod:`MAD.gmath`. Note that :type:`complex` have value semantic like a pair of :type:`number`.

Types promotion
===============

The operations on complex numbers may involve other data types like real numbers leading to few combinations of types. In order to simplify the descriptions, the generic names :var:`num` and :var:`cpx` are used for real and complex numbers respectively. The following table summarizes all valid combinations of types for binary operations involving at least one :type:`complex` type:

=================  ==================  ===============
Left Operand Type  Right Operand Type  Result Type
=================  ==================  ===============
:type:`number`     :type:`complex`     :type:`complex`
:type:`complex`    :type:`number`      :type:`complex`
:type:`complex`    :type:`complex`     :type:`complex`
=================  ==================  ===============

Constructors
============

The constructors for :type:`complex` numbers are directly available from the :mod:`MAD` environment, except for the special case of the imaginary postfix, which is part of the language definition.

.. constant:: i

   The imaginary postfix that qualifies literal numbers as imaginary numbers, i.e. :const:`1i` is the imaginary unit, and :const:`1+2i` is the :type:`complex` number :math:`1+2i`.

.. function:: complex(re_, im_)

   Return the :type:`complex` number equivalent to :expr:`re + im * 1i`. Default: :expr:`re_ = 0`, :expr:`im_ = 0`.

.. function:: tocomplex(str)

   Return the :type:`complex` number decoded from the string :var:`str` containing the literal complex number :const:`"a+bi"` where :var:`a` and :var:`b` are literal numbers, i.e. the strings :const:`"1"`, :const:`"2i"` and :const:`"1+2i"` will give respectively the :type:`complex` numbers :math:`1+0i`, :math:`0+2i` and :math:`1+2i`, or :const:`nil` if :var:`str` does not have this form. The suffix :const:`I` is also accepted, and spaces are allowed only around the string and before the sign of the imaginary part.

Attributes
==========

.. constant:: cpx.re

   The real part of the :type:`complex` number :var:`cpx`.

.. constant:: cpx.im

   The imaginary part of the :type:`complex` number :var:`cpx`.

Functions
=========

.. function:: is_complex(a)

   Return :const:`true` if :var:`a` is a :type:`complex` number, :const:`false` otherwise. This function is only available from the module :mod:`MAD.typeid`.

.. function:: is_scalar(a)

   Return :const:`true` if :var:`a` is a :type:`number` or a :type:`complex` number, :const:`false` otherwise. This function is only available from the module :mod:`MAD.typeid`.

Methods
=======

Operator-like Methods
---------------------

=================  ===================   ===================
Functions          Return values         Metamethods
=================  ===================   ===================
:func:`z:unm()`    :math:`-z`            :func:`__unm(z,_)`
:func:`z:add(z2)`  :math:`z + z_2`       :func:`__add(z,z2)`
:func:`z:sub(z2)`  :math:`z - z_2`       :func:`__sub(z,z2)`
:func:`z:mul(z2)`  :math:`z \cdot z_2`   :func:`__mul(z,z2)`
:func:`z:div(z2)`  :math:`z / z_2`       :func:`__div(z,z2)` [#f1]_
:func:`z:mod(z2)`  :math:`z \mod z_2`    :func:`__mod(z,z2)`
:func:`z:pow(z2)`  :math:`z ^ {z_2}`     :func:`__pow(z,z2)`
:func:`z:eq(z2)`   :math:`z = z_2`       :func:`__eq(z,z2)` [#f3]_
=================  ===================   ===================

Real-like Methods
-----------------

=============================  ====================================================================
Functions                      Return values
=============================  ====================================================================
:func:`z:abs()`                :math:`|\Re(z)|+i\,|\Im(z)|` (component-wise)
:func:`z:acos()`               :math:`\cos^{-1} z`
:func:`z:acosh()`              :math:`\cosh^{-1} z`
:func:`z:acot()`               :math:`\cot^{-1} z`
:func:`z:acoth()`              :math:`\coth^{-1} z`
:func:`z:asin()`               :math:`\sin^{-1} z`
:func:`z:asinc()`              :math:`\frac{\sin^{-1} z}{z}`
:func:`z:asinh()`              :math:`\sinh^{-1} z`
:func:`z:asinhc()`             :math:`\frac{\sinh^{-1} z}{z}`
:func:`z:atan()`               :math:`\tan^{-1} z`
:func:`z:atanh()`              :math:`\tanh^{-1} z`
:func:`z:ceil()`               :math:`\lceil\Re(z)\rceil+i\,\lceil\Im(z)\rceil`
:func:`z:cos()`                :math:`\cos z`
:func:`z:cosh()`               :math:`\cosh z`
:func:`z:cot()`                :math:`\cot z`
:func:`z:coth()`               :math:`\coth z`
:func:`z:exp()`                :math:`\exp z`
:func:`z:floor()`              :math:`\lfloor\Re(z)\rfloor+i\,\lfloor\Im(z)\rfloor`
:func:`z:frac()`               :math:`z - \operatorname{trunc}(z)`
:func:`z:hypot(z2)`            :math:`\sqrt{z^2+z_2^2}` [#f2]_
:func:`z:hypot3(z2,z3)`        :math:`\sqrt{z^2+z_2^2+z_3^2}` [#f2]_
:func:`z:inv(v_)`              :math:`\frac{v}{z}` [#f1]_
:func:`z:invsqrt(v_)`          :math:`\frac{v}{\sqrt z}` [#f1]_
:func:`z:log()`                :math:`\log z`
:func:`z:log10()`              :math:`\log_{10} z`
:func:`z:powi(n)`              :math:`z^n`
:func:`z:round()`              :math:`\lfloor\Re(z)\rceil+i\,\lfloor\Im(z)\rceil`
:func:`z:sin()`                :math:`\sin z`
:func:`z:sinc()`               :math:`\frac{\sin z}{z}`
:func:`z:sinh()`               :math:`\sinh z`
:func:`z:sinhc()`              :math:`\frac{\sinh z}{z}`
:func:`z:sqr()`                :math:`z \cdot z`
:func:`z:sqrt()`               :math:`\sqrt{z}`
:func:`z:tan()`                :math:`\tan z`
:func:`z:tanh()`               :math:`\tanh z`
:func:`z:trunc()`              :math:`\operatorname{trunc} \Re(z)+i\,\operatorname{trunc} \Im(z)`
:func:`z:unit()`               :math:`\frac{z}{|z|}`, :math:`0` for :math:`z=0`
=============================  ====================================================================

In methods :func:`inv()` and :func:`invsqrt()`, default is :expr:`v_ = 1`.

The complex numbers have also the functions of square roots :func:`z:cosrt()`, :func:`z:sincrt()`, :func:`z:cosmrt()`, :func:`z:sincmrt()`, :func:`z:coshrt()`, :func:`z:sinhcrt()`, :func:`z:coshmrt()` and :func:`z:sinhcmrt()`, and the pairs :func:`z:sincos()`, :func:`z:sincosh()`, :func:`z:sincosq()`, :func:`z:sincosmq()`, :func:`z:sincoshq()` and :func:`z:sincoshmq()`, with the definitions given in :doc:`Functions <mad_mod_functions>`, and the method :func:`z:norm()` returning :math:`|z|`.

Complex-like Methods
--------------------

=================  ==============================================
Functions          Return values
=================  ==============================================
:func:`z:cabs()`   :math:`|z|`
:func:`z:carg()`   :math:`\arg z`
:func:`z:conj()`   :math:`z^*`
:func:`z:imag()`   :math:`\Im(z)`
:func:`z:polar()`  :math:`|z|+i\arg z`, i.e. the polar coordinates
:func:`z:proj()`   :math:`\operatorname{proj}(z)`
:func:`z:real()`   :math:`\Re(z)`
:func:`z:rect()`   :math:`\Re(z)\cos \Im(z)+i\,\Re(z)\sin \Im(z)`
:func:`z:reim()`   :math:`\Re(z), \Im(z)`
=================  ==============================================

Error-like Methods
------------------

Error-like methods call C wrappers to the corresponding functions, at machine precision, from the `Faddeeva library <http://ab-initio.mit.edu/Faddeeva>`_ from the MIT, considered as one of the most accurate and fast implementation over the complex plane [FADDEEVA]_ (see :file:`mad_num.c`).

=======================  ==========================================================
Functions                Return values
=======================  ==========================================================
:func:`z:erf()`          :math:`\frac{2}{\sqrt\pi}\int_0^z e^{-t^2} dt`
:func:`z:erfc()`         :math:`1-\operatorname{erf}(z)`
:func:`z:erfi()`         :math:`-i\operatorname{erf}(i z)`
:func:`z:erfcx()`        :math:`e^{z^2}\operatorname{erfc}(z)`
:func:`z:wf()`           :math:`e^{-z^2}\operatorname{erfc}(-i z)`
:func:`z:dawson()`       :math:`\frac{-i\sqrt\pi}{2}e^{-z^2}\operatorname{erf}(iz)`
=======================  ==========================================================

Operators
=========

The operators on :type:`complex` follow the conventional mathematical operations of `Complex numbers <https://en.wikipedia.org/wiki/Complex_number#Relations_and_operations>`__.

.. function:: -cpx

   Return a :type:`complex` resulting from the negation of the operand as computed by :func:`cpx:unm()`.

.. function:: num + cpx
              cpx + num
              cpx + cpx

   Return a :type:`complex` resulting from the sum of the left and right operands as computed by :func:`cpx:add()`.

.. function:: num - cpx
              cpx - num
              cpx - cpx

   Return a :type:`complex` resulting from the difference of the left and right operands as computed by :func:`cpx:sub()`.

.. function:: num * cpx
              cpx * num
              cpx * cpx

   Return a :type:`complex` resulting from the product of the left and right operands as computed by :func:`cpx:mul()`.

.. function:: num / cpx
              cpx / num
              cpx / cpx

   Return a :type:`complex` resulting from the division of the left and right operands as computed by :func:`cpx:div()`. If the right operand is a complex number, the division uses a robust and fast algorithm [#f1]_.

.. function:: num % cpx
              cpx % num
              cpx % cpx

   Return a :type:`complex` resulting from the rest of the division of the left and right operands, i.e. :math:`x - y \lfloor \frac{x}{y} \rfloor`,  as computed by :func:`cpx:mod()`. If the right operand is a complex number, the division uses a robust and fast algorithm [#f1]_.

.. function:: num ^ cpx
              cpx ^ num
              cpx ^ cpx

   Return a :type:`complex` resulting from the left operand raised to the power of the right operand as computed by :func:`cpx:pow()`.

.. function:: num == cpx
              cpx == num
              cpx == cpx

   Return :const:`false` if the real or the imaginary part differ between the left and right operands, :const:`true` otherwise. A number :var:`a` will be interpreted as :math:`a+i0` for the comparison.

References
==========

.. [CPXDIV] R. L. Smith, *"Algorithm 116: Complex division"*, Commun. ACM, 5(8):435, 1962.

.. [CPXDIV2] M. Baudin and R. L. Smith, *"A robust complex division in Scilab"*, October 2012. http://arxiv.org/abs/1210.4539.

.. [FADDEEVA] A. Oeftiger, R. De Maria, L. Deniau et al, *"Review of CPU and GPU Faddeeva Implementations"*, IPAC2016. https://cds.cern.ch/record/2207430/files/wepoy044.pdf.

.. ---------------------------------------

Examples
========

The following example shows the arithmetic, the generic functions and the methods of the complex numbers:

.. code-block:: mad

    local complex in MAD
    local cabs, carg, conj, exp, sqrt in MAD.gmath
    local z = 3+4i
    print(z.re, z.im, cabs(z), conj(z))                   -- 3 4 5 3-4i
    print(z*(1-2i), z/2, z^2)                             -- 11-2i 1.5+2i -7+24i
    print(exp(1i*math.pi), sqrt(-1+0i))                   -- -1+1.2246467991474e-16i 0+1i
    print(complex(1, 2) == 1+2i, carg(1i), z:polar())     -- true 1.5707963267949 5+0.92729521800161i

The functions follow the branch cuts of C99 and respect the sign of a zero imaginary part, e.g. :expr:`sqrt(-1+0i)` :math:`= i` and :expr:`sqrt(-1-0i)` :math:`= -i`, :expr:`log(-1±0i)` :math:`= \pm i\pi`, :expr:`asin(2+0i)` :math:`= \pi/2 + 1.3169578969248i`. The modulus :func:`cabs` does not overflow nor underflow, e.g. :math:`|10^{200}(1+i)| = 1.4142135623731\cdot 10^{200}` and :math:`|10^{-200}(1+i)| = 1.4142135623731\cdot 10^{-200}`, the robust division gives :math:`1/(10^{300}(1+i)) = 5\cdot 10^{-301}(1-i)` and :math:`z/z=1` for :math:`z=10^{300}(1+i)`, while :func:`z:hypot` overflows for the same inputs (footnote 2), unlike the real :func:`hypot` of :doc:`gmath <mad_mod_functions>`. Note that :func:`z:abs` is component-wise, the modulus being :func:`z:cabs`.

.. rubric:: Footnotes

.. [#f1] Division and inverse use a robust and fast complex division algorithm, see [CPXDIV]_ and [CPXDIV2]_ for details. 
.. [#f3] The method :func:`z:eq(z2, tol_)` compares the real and imaginary parts within the absolute tolerance :var:`tol_`. Default: :expr:`tol_ = 0`.
.. [#f2] Hypot and hypot3 methods use a trivial implementation that may lead to numerical overflow/underflow.

