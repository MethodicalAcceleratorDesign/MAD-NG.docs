.. index::
   Numerical ranges

****************
Numerical Ranges
****************

This chapter describes :type:`range` and :type:`logrange` objects that are useful abstraction of numerical loops, intervals, discrete sets, (log)lines and linear spaces. Their constructors are in the :mod:`MAD` environment, and they are handled by their methods. The :type:`range` and :type:`logrange` have value semantic like :type:`number`.

Examples
========

The following example creates ranges and logarithmic ranges by step or by number of points, and applies operators to them, where the multiplication scales the stop and the step but not the start, hence the number of points can change:

.. code-block:: mad

    local range, nrange, nlogrange in MAD
    local r = range(1, 10, 3)                             -- 1, 4, 7, 10
    print(#r, r[2], r:last())                             -- 4 4 10
    for _,v in ipairs(nrange(0, 1, 5)) do io.write(v, ' ') end print() -- 0 0.25 0.5 0.75 1
    local l = nlogrange(1, 1000, 4)                       -- 1, 10, 100, 1000
    print(#l, l[3])                                       -- 4 100
    print((r+1)[1], (-r)[2], (2*r):last())               -- 2 -4 19 (2*r: stop and step scaled)
    local s = range(5, 10)
    print(#s, #(2*s))                                    -- 6 8 (2*s: 5, 7, ..., 19)
    s = 2*(s-s.start) + 2*s.start                        -- 10, 12, ..., 20
    print(#s, s[1], s:last())                            -- 6 10 20

Constructors
============

The constructors for :type:`range` and :type:`logrange` are directly available from the :mod:`MAD` environment. The :type:`logrange` behave as the :type:`range` but they work on logarithmic scale. All constructor functions adjust the value of :var:`step` to ensure stable sizes and iterators across platforms (see the method :func:`adjust` for details).

.. function:: range([start_,] stop, step_)

   Return a :type:`range` object starting at :var:`start`, ending at :var:`stop` (included), with increments of size :var:`step`. Default: :expr:`start_ = 1, step_ = 1`.

.. function:: nrange([start_,] stop, size_)

   Return a :type:`range` object starting at :var:`start`, ending at :var:`stop` (included), with :var:`size` values. Default: :expr:`start_ = 1, size_ = 100`.

.. function:: logrange([start_,] stop, step_)

   Return a :type:`logrange` object starting at :var:`start`, ending at :var:`stop` (included), with increments of factor :var:`step`. The arguments must be positive and :var:`step` different from :const:`1`. Default: :expr:`start_ = 1, step_ = e`.

.. function:: nlogrange([start_,] stop, size_)

   Return a :type:`logrange` object starting at :var:`start`, ending at :var:`stop` (included), with :var:`size` values, where :var:`start` and :var:`stop` must be positive. Default: :expr:`start_ = 1, size_ = 100`.

.. function:: torange(str)

   Return a :type:`range` decoded from the string :var:`str` containing a literal numerical ranges of the form :const:`"a..b"` or :const:`"a..b..c"` where :var:`a`,  :var:`b` and :var:`c` are literal numbers, or :const:`nil` if :var:`str` does not have this form.

Empty Ranges
^^^^^^^^^^^^

   Empty ranges of size zero can be created by fulfilling the constraints :expr:`start > stop` and :expr:`step > 0` or :expr:`start < stop` and :expr:`step < 0` in :type:`range` constructor.

Singleton Ranges
^^^^^^^^^^^^^^^^

   Singleton ranges of size one can be created by fulfilling the constraints :expr:`step > stop-start` for :expr:`start < stop` and :expr:`step < stop-start` for :expr:`stop < start` in :type:`range` constructor or :expr:`size == 1` in :type:`nrange` constructor. In this latter case, :var:`step` will be set to :expr:`step = huge * sign(stop-start)`.

Constant Ranges
^^^^^^^^^^^^^^^

   Constant ranges of infinite size can be created by fulfilling the constraints :expr:`start == stop` and :expr:`step == 0` in :type:`range` constructor, where :expr:`step == 0` with :expr:`start ~= stop` is an error, or :expr:`start == stop` or :expr:`size == inf` in :type:`nrange` constructor, where :var:`step` is set to :const:`0` and the range is constant at :var:`start` whatever :var:`stop` and :var:`size` are, e.g. :expr:`#nrange(1) == inf`.

Attributes
==========

.. constant:: rng.start
              rng.logstart

   The component *start* of the :type:`range` on a linear scale, and of the :type:`logrange` on a logarithmic scale (natural logarithm), see :func:`rng:ranges()` for the linear values. 

.. constant:: rng.stop
              rng.logstop

   The component *stop* of the :type:`range` on a linear scale, and of the :type:`logrange` on a logarithmic scale. 

.. constant:: rng.step
              rng.logstep

   The component *step* of the :type:`range` on a linear scale, and of the :type:`logrange` on a logarithmic scale, which may slightly differ from the value provided to the constructors due to adjustment. 

Functions
=========

.. function:: is_range(a)
              is_logrange(a)

   Return :const:`true` if :var:`a` is respectively a :type:`range` or a :type:`logrange`, :const:`false` otherwise. These functions are only available from the module :mod:`MAD.typeid`.

.. function:: isa_range(a)

   Return :const:`true` if :var:`a` is a :type:`range` or a :type:`logrange` (i.e. is-a range), :const:`false` otherwise. This function is only available from the module :mod:`MAD.typeid`.

Methods
=======

Unless specified, the object :var:`rng` that owns the methods represents either a :type:`range` or a :type:`logrange`. For a :type:`logrange`, the methods :func:`reverse`, :func:`unm`, :func:`add`, :func:`sub`, :func:`mul` and :func:`div` and the corresponding operators apply to the components on the logarithmic scale, e.g. :expr:`logrange(1,100,10)+1` has :var:`start` and :var:`stop` multiplied by :math:`e`.

.. function:: rng:is_empty()

   Return :const:`false` if :var:`rng` contains at least one value, :const:`true` otherwise.

.. function:: rng:same()

   Return :var:`rng` itself. This method is the identity for objects with value semantic.

.. function:: rng:copy()

   Return :var:`rng` itself. This method is the identity for objects with value semantic.

.. function:: rng:ranges()

   Return the values of :var:`start`, :var:`stop` and :var:`step`, fully characterising the range :var:`rng`.

.. function:: rng:size()

   Return the number of values contained by the range :var:`rng`, i.e. its size that is the number of steps plus one.

.. function:: rng:value(x)

   Return the interpolated value at :var:`x`, i.e. interpreting the range  :var:`rng` as a (log)line with equation :expr:`start + x * step`.

.. function:: rng:get(x)
   
   Return :func:`rng:value(x)` if the result is inside the range's bounds, :const:`nil` otherwise. 

.. function:: rng:last()

   Return the last value inside the bounds of the range :var:`rng`, :const:`nil` otherwise. 

.. function:: rng:adjust()

   Return a range with a :var:`step` adjusted.

   The internal quantity :var:`step` is adjusted if the computed size is close to an integer by :math:`\pm10^{-12}`. Then the following properties should hold even for rational binary numbers given a consistent input for :var:`start`, :var:`stop`, :var:`step` and :var:`size`:

   - :expr:`#range(start, stop, step)               == size`
   - :expr:`nrange(start, stop, size).step          == step`
   - :expr:`range (start, stop, step):value(size-1) == stop`
   
   The maximum adjustment is :expr:`step = step * (1-eps)^2`, beyond this value it is the user responsibility to provide better inputs.

   The input is consistent when :var:`stop` is the floating point value of :expr:`start + (size-1)*step`, e.g. for the 10000 ranges of 37 values with :var:`start` in :math:`[-9.9, 10]` by 0.1 and :var:`step` in :math:`[0.01, 0.5]` by 0.01, the first and the last properties always hold, and the second one to 7 :const:`eps` (relative), exactly for 6097 of them. The three properties hold exactly for binary rational inputs, e.g. for the 10000 ranges with :var:`start` in :math:`[-99, 100]/16` by 1/16 and :var:`step` in :math:`[1, 50]/128` by 1/128. Decimal or irrational inputs may be inconsistent by one unit in the last place, then the size is still right but the last value differs from :var:`stop`, e.g. :expr:`range(1e-3, 1e-2, 1e-3):last()` is :const:`0.0099999999999999985` and :expr:`range(0, 2*pi, pi/50):last()` is :math:`2\pi` minus one unit in the last place, while :expr:`nrange(0, 0.3, 4).step` is not :const:`0.1` since :expr:`3*0.1 ~= 0.3`. Hence the last value of a range must be compared to :var:`stop` with a tolerance.

.. function:: rng:bounds()

   Return the lower bound, the upper bound and the step made positive (the factor made greater than one for :type:`logrange`) characterising the boundaries of the range :var:`rng` interpreted as an interval, i.e. :var:`start` and :var:`last` (as computed by :func:`rng:last()`) in increasing order, or :const:`nil` if :var:`rng` is empty.

.. function:: rng:overlap(rng2)

   Return :const:`true` if :var:`rng` and :var:`rng2` overlap, i.e. have intersecting bounds, :const:`false` otherwise.
   
.. function:: rng:reverse()

   Return a range which is the reverse of the range :var:`rng`, i.e. swap :var:`start` and :var:`stop`, and reverse :var:`step`.

.. function:: rng:log()

   Return a :type:`logrange` with the components :expr:`log(start)`, :expr:`log(stop)` and :expr:`log(step)` (:const:`1` if :var:`step` is :const:`1`, i.e. a factor :math:`e`) of the :type:`range` :var:`rng`, without check nor adjustment, i.e. a raw conversion: the logrange is valid only for positive :var:`start` and :var:`stop`, e.g. :expr:`range(1,1000,10):log() == logrange(1,1000,10)`.

.. function:: rng:unm()

   Return a range with all components :var:`start`, :var:`stop` and :var:`step` negated.

.. function:: rng:add(num)

   Return a range with :var:`start` and :var:`stop` shifted by :expr:`num`.

.. function:: rng:sub(num)

   Return a range with :var:`start` and :var:`stop` shifted by :expr:`-num`.

.. function:: rng:mul(num)

   Return a range with :var:`stop` and :var:`step` scaled by :expr:`num`, the :var:`start` being unchanged (on the logarithmic scale for a :type:`logrange`).

.. function:: rng:div(num)

   Return a range with :var:`stop` and :var:`step` scaled by :expr:`1/num`, the :var:`start` being unchanged.

.. function:: rng:tostring()

   Return a :type:`string` encoding the range :var:`rng` into a literal numerical ranges of the form :const:`"a..b"` or :const:`"a..b..c"` where :var:`a`,  :var:`b` and :var:`c` are literal numbers.

.. function:: rng:totable()

   Return a :type:`table` filled with :expr:`#rng` values computed by :func:`rng:value()`. Note that ranges are objects with a very small memory footprint while the generated tables can be huge.

Operators
=========

.. function:: #rng

   Return the number of values contained by the range :var:`rng`, i.e. it is equivalent to :expr:`rng:size()`.

.. function:: rng[n]

   Return the value at index :var:`n` contained by the range :var:`rng`, i.e. it is equivalent to :expr:`rng:get(round(n-1))`.

.. function:: -rng

   Equivalent to :expr:`rng:unm()`. 

.. function:: rng + num
              num + rng

   Equivalent to :expr:`rng:add(num)`. 

.. function:: rng - num

   Equivalent to :expr:`rng:sub(num)`.

.. function:: num - rng

   Equivalent to :expr:`rng:unm():add(num)`.

.. function:: num * rng
              rng * num

   Equivalent to :expr:`rng:mul(num)`.

.. function:: rng / num

   Equivalent to :expr:`rng:div(num)`.

.. function:: rng == rng2

   Return :const:`true` if :var:`rng` and :var:`rng2` are of same kind, have equal :var:`start` and :var:`stop`, and their :var:`step` have a relative difference below :math:`10^{-12}`, :const:`false` otherwise.

Iterators
=========

.. function:: ipairs(rng)
   :noindex:

   Return an :type:`ipairs` iterator suitable for generic :const:`for` loops, equivalent to the method :func:`rng:iter()`. The generated values are those returned by :func:`rng:value(i)`. 
