.. index::
   Monomials

*********
Monomials
*********

This chapter describes `Monomial <https://en.wikipedia.org/wiki/Monomial>`_ objects useful to encode the variables powers of `Multivariate <https://en.wikipedia.org/wiki/Multivariable_calculus>`_ `Taylor Series <https://en.wikipedia.org/wiki/Taylor_series>`_ used by the `Differential Algebra <https://en.wikipedia.org/wiki/Differential_algebra>`_ library of MAD-NG. The module for monomials is not exposed, only the constructor is visible from the :mod:`MAD` environment and thus, monomials must be handled directly by their methods. Monomial objects do not know to which variables the stored orders belong, the relationship is only through the indexes. Note that monomials are objects with reference semantic that store variable orders as 8-bit unsigned integers, thus arithmetic on variable orders occurs in the ring :math:`\mathbb{N}/2^8\mathbb{N}`. 

Constructors
============

The constructor for :type:`monomial` is directly available from the :mod:`MAD` environment.

.. function:: monomial([len_,] ord_)

   Return a :type:`monomial` of size :var:`len` with the variable orders set to the values given by :var:`ord`, as computed by :func:`mono:fill(ord_)`. If :var:`ord` is omitted then :var:`len` must be provided. Default: :expr:`len_ = #ord`, :expr:`ord_ = 0`.

Attributes
==========

.. constant:: mono.n

   The number of variable orders in :var:`mono`, i.e. its size or length.

Functions
=========

.. function:: is_monomial(a)

   Return :const:`true` if :var:`a` is a :type:`monomial`, :const:`false` otherwise. This function is only available from the module :mod:`MAD.typeid`.

Methods
=======

The optional argument :var:`r_` represents a destination placeholder for results.

.. function:: mono:same(n_)

   Return a monomial of length :var:`n` filled with zeros. Default: :expr:`n_ = #mono`.

.. function:: mono:copy(r_)

   Return a copy of :var:`mono`. If :var:`r_` is provided, only its first :expr:`min(#mono, #r_)` variable orders are overwritten.

.. function:: mono:fill(ord_)

   Return :var:`mono` with the variable orders set to the values given by :var:`ord`. Default: :expr:`ord_ = 0`. For a :type:`list` or a :type:`string`, only the first :expr:`min(#mono, #ord)` variable orders are set, the others are left unchanged.

   - If :var:`ord` is a :type:`number` then all variable orders are set to the value of :var:`ord`.
   
   - If :var:`ord` is a :type:`list` then all variable orders are set to the values given by :var:`ord`.
   
   - If :var:`ord` is a :type:`string` then all variable orders are set to the values given by :var:`ord`, where each character in the set :const:`[0-9A-Za-z]` is interpreted as a variable order in the `Basis 62 <https://en.wikipedia.org/wiki/Base62>`_, e.g. the string :const:`"Bc"` will be interpreted as a monomial with variable orders 11 and 38. Characters not in the set :const:`[0-9A-Za-z]` are not allowed and lead to an undefined behavior, meaning that orders :math:`\ge 62` cannot be safely specified through strings.

.. function:: mono:min(n_, o_)

   Return the minimum variable order of :var:`mono`, restricted to the variables of indexes :var:`o_` :math:`+1` to :var:`n_`, i.e. skipping the :var:`o_` first variables. Default: :expr:`n_ = #mono`, :expr:`o_ = 0`.

.. function:: mono:max(n_, o_)

   Return the maximum variable order of :var:`mono`, restricted to the variables of indexes :var:`o_` :math:`+1` to :var:`n_` (same as :func:`mono:min`).

.. function:: mono:ord(n_, o_)

   Return the order of :var:`mono`, that is the sum of all the variable orders, restricted to the variables of indexes :var:`o_` :math:`+1` to :var:`n_` (same as :func:`mono:min`).

.. function:: mono:ordp(n_, o_, step_)

   Return the product of the variable orders of :var:`mono` at every :var:`step_`, restricted to the variables of indexes :var:`o_` :math:`+1` to :var:`n_` (same as :func:`mono:min`). Default: :expr:`step_ = 1`.

.. function:: mono:ordpf(n_, o_, step_)

   Return the product of the factorial of the variable orders of :var:`mono` at every :var:`step_`, restricted to the variables of indexes :var:`o_` :math:`+1` to :var:`n_` (same as :func:`mono:min`). Default: :expr:`step_ = 1`.

.. function:: mono:add(mono2, r_)

   Return the sum of the monomials :var:`mono` and :var:`mono2`, that is the sum of all their variable orders, i.e. :math:`(o_1 + o_2) \mod 256` where :math:`o_1` and :math:`o_2` are two variable orders at the same index in :var:`mono` and :var:`mono2`.

.. function:: mono:sub(mono2, r_)

   Return the difference of the monomials :var:`mono` and :var:`mono2`, that is the subtraction of all their variable orders, i.e. :math:`\max(o_1 - o_2, 0)` where :math:`o_1` and :math:`o_2` are two variable orders at the same index in :var:`mono` and :var:`mono2`.

.. function:: mono:concat(mono2, r_)

   Return the concatenation of the monomials :var:`mono` and :var:`mono2`.

.. function:: mono:reverse(r_)

   Return the reverse of the monomial :var:`mono`.

.. function:: mono:totable()

   Return a :type:`list` containing all the variable orders of :var:`mono`.

.. function:: mono:tostring(sep_)

   Return a :type:`string` containing all the variable orders of :var:`mono` encoded with characters in the set :const:`[0-9A-Za-z]` and separated by the :type:`string` :var:`sep`. Default: :expr:`sep_ = ''`.

Operators
=========

The binary operators accept monomials of different lengths, the missing variable orders of the shorter monomial being considered as zeros; the result of :expr:`+` and :expr:`-` has the length of the longer monomial.

.. function:: #mono

   Return the number of variable orders in :var:`mono`, i.e. its length.

.. function:: mono[n]

   Return the variable order at index :var:`n` for :expr:`1 <= n <= #mono`, :const:`nil` otherwise.

.. function:: mono[n] = v

   Assign the value :var:`v` to the variable order at index :var:`n` for :expr:`1 <= n <= #mono`, otherwise raise an *"out of bounds"* error.

.. function:: mono + mono2

   Equivalent to :expr:`mono:add(mono2)`.

.. function:: mono - mono2

   Equivalent to :expr:`mono:sub(mono2)`.

.. function:: mono < mono2

   Return :const:`false` if one variable order in :var:`mono` is greater or equal to the variable order at the same index in :var:`mono2`, :const:`true` otherwise.

.. function:: mono <= mono2

   Return :const:`false` if one variable order in :var:`mono` is greater than the variable order at the same index in :var:`mono2`, :const:`true` otherwise.

.. function:: mono == mono2

   Return :const:`false` if one variable order in :var:`mono` is not equal to the variable order at the same index in :var:`mono2`, :const:`true` otherwise.

.. function:: mono .. mono2

   Equivalent to :expr:`mono:concat(mono2)`.

Iterators
=========

.. function:: ipairs(mono)
   :noindex:

   Return an :type:`ipairs` iterator suitable for generic :const:`for` loops. The generated values are those returned by :func:`mono[i]`. 

Examples
========

The following example creates monomials from a string and a list, and uses their methods and operators:

.. code-block:: mad

    local monomial in MAD
    local m = monomial('1023')                            -- x1 x3^2 x4^3
    print(#m, m:ord(), m:tostring(), m[3])                -- 4 6 1023 2
    local n = monomial{0,1,0,0}
    print((m+n):tostring(), m:min(), m:max())            -- 1123 0 3
    print(m == monomial('1023'), m <= monomial('2124'), m < monomial('2124')) -- true true false

