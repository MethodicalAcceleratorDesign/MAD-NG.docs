.. index::
   Pseudo-random number generator
   PRNG

**************
Random Numbers
**************

The module :mod:`gmath` provides Pseudo-Random Number Generators (PRNGs) with uniform, gaussian, truncated gaussian and Poisson distributions, see `Generators`_ for their algorithms. They are used e.g. by the :doc:`errors <mad_cmd_errors>` command and by the quantum radiation.

All PRNG *functions* (except constructors) are wrappers around PRNG *methods* with the same name, and expect an optional PRNG :obj:`prng_` as first parameter. If this optional PRNG :obj:`prng_` is omitted, i.e. not provided, these functions will use the current global PRNG by default.

Examples
========

The following example shows how to reproduce a sequence of random numbers with the default generator, and how to use an independent generator, here to estimate the variance of the normal distribution:

.. code-block:: mad

    local randnew, randseed, rand, randtn, randp in MAD.gmath
    local printf in MAD.utility
    randseed(123)                                         -- reproducible sequence
    local a = rand()                                      -- uniform in [0,1)
    randseed(123)
    print(a == rand())                                    -- true
    local g = randnew()                                   -- independent generator
    g:randseed(42)
    local s, n = 0, 100000
    for i=1,n do s = s + g:randn()^2 end                  -- normal distribution
    printf("%.2f\n", s/n)                                 -- variance close to 1.00
    print(randtn(2) <= 2, randp(3) >= 0)                  -- true true

Constructors
============

.. function:: randnew ()

   Return a new Xoshiro256\*\* PRNG whose state is jumped by :math:`2^{128}` from the PRNG returned by the previous call, i.e. a stream of :math:`2^{128}` numbers that does not overlap with the streams of the other PRNGs returned by :func:`randnew`, nor with the initial global PRNG, unless it is initialized with a seed. The sequence of streams is the same for each run.

.. function:: xrandnew ()

   Return a new MAD-X PRNG initialized with default seed 123456789. Hence, all new MAD-X PRNG will generate the same sequence until they are initialized with a user-defined seed.

Functions
=========

.. function:: randset (prng_)

   Set the current global PRNG to :obj:`prng` (if provided) and return the previous global PRNG.

.. function:: is_randgen(a)

   Return :const:`true` if :var:`a` is a PRNG, :const:`false` otherwise. This function is only available from the module :mod:`MAD.typeid`.

.. function:: is_xrandgen(a)

   Return :const:`true` if :var:`a` is a MAD-X PRNG, :const:`false` otherwise. This function is only available from the module :mod:`MAD.typeid`.

Methods
=======

All methods are also provided as functions from the module :mod:`MAD.gmath` for convenience. If the PRNG is not provided, the current global PRNG is used instead.

.. function:: prng:randseed (seed)
              randseed ([prng_,] seed)

   Set the seed of the PRNG :obj:`prng` to :var:`seed`.

.. function:: prng:rand ()
              rand (prng_)
              
   Return a new pseudo-random number in the range :const:`[0, 1)` from the PRNG :obj:`prng`.

.. function:: prng:randi ()
              randi (prng_)

   Return a new pseudo-random number in the range of a :type:`u64_t` from the PRNG :obj:`prng` (:type:`u32_t` for the MAD-X PRNG).

.. function:: prng:randn ()
              randn (prng_)

   Return a new pseudo-random gaussian number in the range :const:`[-inf, +inf]` from the PRNG :obj:`prng` by using the Box-Muller transformation (Marsaglia's polar form) to a pseudo-random number in the range :const:`[0, 1)`.

.. function:: prng:randtn (cut_)
              randtn ([prng_,] cut_)

   Return a new truncated pseudo-random gaussian number in the range :const:`[-cut_, +cut_]` from the PRNG :obj:`prng` by using iteratively the method :func:`prng:randn()`. This simple algorithm is actually used for compatibility with MAD-X.
   The cut is taken in absolute value and must be nonzero. Default: :expr:`cut_ = +inf`.

.. function:: prng:randp (lmb_)
              randp ([prng_,] lmb_)

   Return a new pseudo-random poisson number in the range :const:`[0, +inf]` from the PRNG :obj:`prng` with parameter :math:`\lambda > 0` by using the *inverse transform sampling* method on pseudo-random numbers for :math:`\lambda \leq 128`, and the normal approximation :math:`\lfloor \sqrt{\lambda}\,n + \lambda + 0.5 \rfloor` (with :math:`n` gaussian) above.
   Default: :expr:`lmb_ = 1`.

Iterators
=========

.. function:: ipairs(prng)
   :noindex:

   Return an :type:`ipairs` iterator suitable for generic :const:`for` loops. The generated values are those returned by :func:`prng:rand()`. 

Generators
==========

The default PRNG of the module :mod:`gmath` is the *Xoshiro256\*\** (XOR/shift/rotate) variant of the `XorShift <https://en.wikipedia.org/wiki/Xorshift>`_ PRNG family [XORSHFT03]_, an all-purpose, rock-solid generator with a period of :math:`2^{256}-1` that supports long jumps of period :math:`2^{128}`. This PRNG is also the default implementation of recent versions of Lua (not LuaJIT, see below) and GFortran. See https://prng.di.unimi.it for details about Xoshiro/Xoroshiro PRNGs.

The module :mod:`math` of LuaJIT provides an implementation of the *Tausworthe* PRNG [TAUSWTH96]_, which has a period of :math:`2^{223}` but doesn't support long jumps, and hence uses a single global PRNG.

The module :mod:`gmath` also provides an implementation of the simple global PRNG of MAD-X for comparison.

It's worth mentioning that none of these PRNG are cryptographically secure generators, they are nevertheless superior to the commonly used *Mersenne Twister* PRNG [MERTWIS98]_, with the exception of the MAD-X PRNG.

Verified properties
===================

For :math:`10^6` draws of the generator :expr:`randnew():randseed(1)`, the moments agree with the distributions within the statistical errors:

.. list-table::
   :header-rows: 1
   :widths: 30 20 25 25

   * - Distribution
     - Moment
     - Measured
     - Exact (statistical error)
   * - :func:`randn`
     - mean
     - 0.0005
     - 0 (0.0010)
   * -
     - variance
     - 0.9996
     - 1 (0.0014)
   * -
     - skewness
     - -0.0009
     - 0 (0.0024)
   * -
     - kurtosis
     - 2.9924
     - 3 (0.0049)
   * - :func:`rand`
     - mean
     - 0.50014
     - :math:`1/2` (0.00029)
   * -
     - variance
     - 0.08334
     - :math:`1/12` (0.00007)
   * - :func:`randp`, :math:`\lambda=3.7`
     - mean
     - 3.7008
     - 3.7 (0.0019)
   * -
     - variance
     - 3.7028
     - 3.7 (0.0056)
   * - :func:`randtn`, cut 2
     - variance
     - 0.7741
     - :math:`1-2c\,\varphi(c)/(2\Phi(c)-1)=0.7737` (0.0009)
   * -
     - largest value
     - 1.99999
     - 2

References
==========

.. [XORSHFT03] G. Marsaglia, *"Xorshift RNGs"*, Journal of Statistical Software, 8 (14), July 2003. doi:10.18637/jss.v008.i14.

.. [TAUSWTH96] P. L'Ecuyer, *"Maximally Equidistributed Combined Tausworthe Generators"*, Mathematics of Computation, 65 (213), 1996, p203-213.

.. [MERTWIS98] M. Matsumoto and T. Nishimura, *"Mersenne Twister: A 623-dimensionally equidistributed uniform pseudorandom number generator"*. ACM Trans. on Modeling and Comp. Simulation, 8 (1), Jan. 1998, p3-30.
