.. index::
   Types

*****
Types
*****

This chapter describes some types identification and concepts setup defined by the module :mod:`MAD.typeid`. The module :mod:`typeid` is extended by types from other modules on load like e.g. :type:`is_range`, :type:`is_complex`, :type:`is_matrix`, :type:`is_tpsa`, etc...   

Typeids
=======

All the functions listed hereafter return only :const:`true` or :const:`false` when identifying types.

Primitive Types
---------------

The following table shows the functions for identifying the primitive type of LuaJIT, i.e. using :expr:`type(a) == 'the_type'` 

========================  ====================================
Functions                 Return :const:`true` if :var:`a`
========================  ====================================
:func:`is_nil(a)`         is a :type:`nil`
:func:`is_boolean(a)`     is a :type:`boolean`
:func:`is_number(a)`      is a :type:`number`
:func:`is_string(a)`      is a :type:`string`
:func:`is_function(a)`    is a :type:`function`
:func:`is_table(a)`       is a :type:`table`
:func:`is_userdata(a)`    is a :type:`userdata`
:func:`is_coroutine(a)`   is a :type:`thread` [#f1]_
:func:`is_cdata(a)`       is a :type:`cdata`
========================  ====================================

Extended Types
--------------

The following table shows the functions for identifying the extended types, which are primitive types with some extensions, specializations or value ranges. 

=========================  ====================================
Functions                  Return :const:`true` if :var:`a`
=========================  ====================================
:func:`is_nan(a)`          is   :const:`nan` (Not a Number)
:func:`is_true(a)`         is   :const:`true`
:func:`is_false(a)`        is   :const:`false`
:func:`is_logical(a)`      is a :type:`boolean` or :const:`nil`
:func:`is_finite(a)`       is a :type:`number` with :math:`|a| < \infty`
:func:`is_infinite(a)`     is a :type:`number` with :math:`|a| = \infty`
:func:`is_positive(a)`     is a :type:`number` with :math:`a > 0`
:func:`is_negative(a)`     is a :type:`number` with :math:`a < 0`
:func:`is_zpositive(a)`    is a :type:`number` with :math:`a \ge 0`
:func:`is_znegative(a)`    is a :type:`number` with :math:`a \le 0`
:func:`is_nonzero(a)`      is a :type:`number` with :math:`a \ne 0`
:func:`is_integer(a)`      is a :type:`number` with :math:`-2^{52} \le a \le 2^{52}` and no fractional part
:func:`is_int32(a)`        is a :type:`number` with :math:`-2^{31} \le a < 2^{31}` and no fractional part
:func:`is_natural(a)`      is an :type:`integer` with :math:`a \ge 0`
:func:`is_index(a)`        is an :type:`integer` with :math:`0 < a < 2^{32}`
:func:`is_nznatural(a)`    is an :type:`integer` with :math:`a > 0`
:func:`is_even(a)`         is an even :type:`integer`
:func:`is_odd(a)`          is an odd :type:`integer`
:func:`is_decimal(a)`      is a :type:`number` that is not an :type:`integer`
:func:`is_emptystring(a)`  is a :type:`string` with :expr:`#a == 0`
:func:`is_identifier(a)`   is a :type:`string` with valid identifier characters, i.e. :expr:`%s*[_%a][_%w]*%s*`
:func:`is_rawtable(a)`     is a :type:`table`  with no metatable
:func:`is_emptytable(a)`   is a :type:`table`  with no element
:func:`is_file(a)`         is a :type:`userdata` with :expr:`io.type(a) ~= nil`
:func:`is_openfile(a)`     is a :type:`userdata` with :expr:`io.type(a) == 'file'`
:func:`is_closedfile(a)`   is a :type:`userdata` with :expr:`io.type(a) == 'closed file'`
:func:`is_emptyfile(a)`    is an open :type:`file` with no content
=========================  ====================================

The bounds are inclusive and exact, e.g. :math:`\pm 2^{52}` are integers but :math:`2^{52}+1` and :math:`2^{53}` are not, hence :func:`is_decimal` is true for the numbers beyond :math:`2^{52}` (e.g. :const:`1e300`), for :const:`inf` and for :const:`nan`, which are neither finite integers nor naturals. :const:`-0` is an even natural, not positive nor negative, and :math:`-2^{31}` is an *int32* but :math:`2^{31}` is not.

MAD-NG Types
------------

The modules of MAD-NG extend the :mod:`typeid` module with the following functions identifying their types and objects:

==============================  ====================================================
Functions                       Return :const:`true` if :var:`a` is
==============================  ====================================================
:func:`is_object(a)`            an :doc:`object <mad_gen_object>`
:func:`is_beam(a)`              a :doc:`beam <mad_gen_beam>`
:func:`is_beta0(a)`             a :doc:`beta0 block <mad_gen_beta0>`
:func:`is_element(a)`           an :doc:`element <mad_gen_elements>`
:func:`is_sequence(a)`          a :doc:`sequence <mad_gen_sequence>`
:func:`is_mtable(a)`            a :doc:`mtable <mad_gen_mtable>`
:func:`is_command(a)`           a command, e.g. :var:`track` or :var:`twiss`
:func:`is_geomflw(a)`           a map flow of :var:`survey`
:func:`is_dynmflw(a)`           a map flow of :var:`track` (also used by :var:`cofind` and :var:`twiss`)
:func:`is_nform(a)`             a normal form, see :doc:`Generic Physics <mad_mod_gphys>`
:func:`is_functor(a)`           a :doc:`functor <mad_mod_functor>`
:func:`is_complex(a)`           a :doc:`complex number <mad_mod_cplxnum>`
:func:`is_scalar(a)`            a *number* or a *complex*
:func:`is_range(a)`             a :doc:`range <mad_mod_numrange>`
:func:`is_logrange(a)`          a :doc:`logrange <mad_mod_numrange>`
:func:`isa_range(a)`            a *range* or a *logrange*
:func:`is_matrix(a)`            a :doc:`matrix <mad_mod_linalg>`
:func:`is_cmatrix(a)`           a complex matrix
:func:`is_imatrix(a)`           an integer matrix
:func:`isa_matrix(a)`           a *matrix* or a *cmatrix*
:func:`isy_matrix(a)`           a *matrix*, a *cmatrix* or an *imatrix*
:func:`is_vector(a)`            a vector, i.e. a *matrix* with one row or one column
:func:`is_cvector(a)`           a complex vector
:func:`is_ivector(a)`           an integer vector
:func:`isa_vector(a)`           a *vector* or a *cvector*
:func:`isy_vector(a)`           a *vector*, a *cvector* or an *ivector*
:func:`is_monomial(a)`          a :doc:`monomial <mad_mod_monomial>`
:func:`is_gtpsad(a)`            a GTPSA descriptor, see :doc:`Differential Algebra <mad_mod_diffalg>`
:func:`is_tpsa(a)`              a :doc:`tpsa <mad_mod_diffalg>`
:func:`is_ctpsa(a)`             a complex tpsa
:func:`isa_tpsa(a)`             a *tpsa* or a *ctpsa*
:func:`is_damap(a)`             a :doc:`damap <mad_mod_diffmap>`
:func:`is_cdamap(a)`            a complex damap
:func:`isa_damap(a)`            a *damap* or a *cdamap*
:func:`is_randgen(a)`           a :doc:`random number generator <mad_mod_randnum>`
:func:`is_xrandgen(a)`          a MAD-X random number generator
:func:`isa_randgen(a)`          a *randgen* or a *xrandgen*
==============================  ====================================================

Concepts
========

Concepts are an extension of types looking at their behavior. The concepts are more based on supported metamethods (or methods) than on the types themself and their valid range of values.

==========================  ====================================
Functions                   Return :const:`true` if :var:`a`
==========================  ====================================
:func:`is_value(a)`         is a :type:`nil`, a :type:`boolean`, a :type:`number` or a :type:`string`
:func:`is_reference(a)`     is not a :type:`value`
:func:`is_empty(a)`         is a :type:`mappable` and 1st iteration returns :const:`nil`
:func:`is_lengthable(a)`    supports operation :expr:`#a`
:func:`is_iterable(a)`      supports operation :expr:`ipairs(a)`
:func:`is_mappable(a)`      supports operation :expr:`pairs(a)`
:func:`is_indexable(a)`     supports operation :expr:`a[?]`
:func:`is_extendable(a)`    supports operation :expr:`a[]=?`
:func:`is_callable(a)`      supports operation :expr:`a()`
:func:`is_equalable(a)`     supports operation :expr:`a == ?`
:func:`is_orderable(a)`     supports operation :expr:`a < ?`
:func:`is_concatenable(a)`  supports operation :expr:`a .. ?`
:func:`is_negatable(a)`     supports operation :expr:`-a`
:func:`is_addable(a)`       supports operation :expr:`a + ?`
:func:`is_subtractable(a)`  supports operation :expr:`a - ?`
:func:`is_multipliable(a)`  supports operation :expr:`a * ?`
:func:`is_dividable(a)`     supports operation :expr:`a / ?`
:func:`is_modulable(a)`     supports operation :expr:`a % ?`
:func:`is_powerable(a)`     supports operation :expr:`a ^ ?`
:func:`is_copiable(a)`      supports metamethod :expr:`__copy()`
:func:`is_sameable(a)`      supports metamethod :expr:`__same()`
:func:`is_tablable(a)`      supports metamethod :expr:`__totable()`
:func:`is_stringable(a)`    supports metamethod :expr:`__tostring()`
:func:`is_mutable(a)`       defines metamethod :expr:`__metatable()`
:func:`is_restricted(a)`    has metamethods for restriction, see :func:`wrestrict()`
:func:`is_protected(a)`     has metamethods for protection, see :func:`wprotect()`
:func:`is_deferred(a)`      has metamethods for deferred expressions, see :func:`deferred()`
:func:`is_same(a,b)`        has the same type and metatable as :var:`b`
==========================  ====================================

The functions in the following table are complementary to concepts and usually used to prevent an error during concepts checks.

===========================  ====================================
Functions                    Return :const:`true` if 
===========================  ====================================
:func:`has_member(a,b)`      :expr:`a[b]` is not :const:`nil`
:func:`has_method(a,f)`      :expr:`a[f]` is a :type:`callable`
:func:`has_metamethod(a,f)`  metamethod :var:`f` is defined
:func:`has_metatable(a)`     :var:`a` has a metatable
===========================  ====================================

.. function:: is_metaname(a)

   Returns :const:`true` if the :type:`string` :var:`a` is a valid metamethod name, :const:`false` otherwise.

.. function:: get_metatable(a)

   Returns the metatable of :var:`a` even if :var:`a` is a :type:`cdata`, which is not the case of :func:`getmetatable()`.

.. function:: get_metamethod(a,f)

   Returns the metamethod (or method) :var:`f` of :var:`a` even if :var:`a` is a :type:`cdata` and :var:`f` is only reachable through the metatable, or :const:`nil`.

Setting Concepts
----------------

.. data:: typeid.concept

   The :type:`table` :var:`concept` contains the lists of concepts that can be passed to the function :func:`set_concept` to prevent the use of their associated metamethods. The concepts can be combined together by adding them, e.g. :expr:`not_comparable = not_equalable + not_orderable`.

===========================  ====================================
Concepts                     Associated metamethods
===========================  ====================================
:const:`not_lengthable`      :func:`__len`
:const:`not_iterable`        :func:`__ipairs` (and :func:`__pairs`, see :func:`set_concept`)
:const:`not_mappable`        :func:`__ipairs` and :func:`__pairs`
:const:`not_scannable`       :func:`__len`, :func:`__ipairs` and :func:`__pairs`
:const:`not_indexable`       :func:`__index`
:const:`not_extendable`      :func:`__newindex`
:const:`not_callable`        :func:`__call`
:const:`not_equalable`       :func:`__eq`
:const:`not_orderable`       :func:`__lt` and :func:`__le`
:const:`not_comparable`      :func:`__eq`, :func:`__lt` and :func:`__le`
:const:`not_concatenable`    :func:`__concat`
:const:`not_copiable`        :func:`__copy` and :func:`__same`
:const:`not_tablable`        :func:`__totable`
:const:`not_stringable`      :func:`__tostring`
:const:`not_mutable`         :func:`__metatable` (protected), and the metatable itself becomes read-only
:const:`not_negatable`       :func:`__unm`
:const:`not_addable`         :func:`__add`
:const:`not_subtractable`    :func:`__sub`
:const:`not_additive`        :func:`__add` and :func:`__sub`
:const:`not_multipliable`    :func:`__mul`
:const:`not_dividable`       :func:`__div`
:const:`not_multiplicative`  :func:`__mul` and :func:`__div`
:const:`not_modulable`       :func:`__mod`
:const:`not_powerable`       :func:`__pow`
===========================  ====================================

.. function:: set_concept(mt, concepts, strict_)

   Return the metatable :var:`mt` after setting the metamethods associated to the combination of concepts set in :var:`concepts` to prevent their use. The concepts can be combined together by adding them, e.g. :expr:`not_comparable = not_equalable + not_orderable`. Metamethods can be overridden if :expr:`strict = false`, otherwise the overload is silently discarded. If :var:`concepts` contains :const:`not_iterable` or :const:`not_mappable` and :func:`__ipairs` is defined after the update, then :func:`__pairs` is set to :func:`__ipairs` whatever :var:`strict` is, i.e. :func:`pairs` is equivalent to :func:`ipairs`.

.. function:: wrestrict(a)

   Return a proxy for :var:`a` which behaves like :var:`a`, except that it prevents existing indexes from being modified while allowing new ones to be created, i.e. :var:`a` is :type:`extendable`.

.. function:: wprotect(a)

   Return a proxy for :var:`a` which behaves like :var:`a`, except that it prevents existing indexes from being modified and does not allow new ones to be created, i.e. :var:`a` is :type:`readonly`.

.. function:: wunprotect(a)

   Return :var:`a` from the proxy, i.e. expect a restricted or a protected :var:`a`.

.. function:: deferred(a)

   Return a proxy for :var:`a` which behaves like :var:`a` except that elements of type :type:`function` will be considered as deferred expressions and evaluated on read, i.e. returning their results in their stead.

       
.. ------------------------------------------------------------

Examples
========

The following example checks the types of some values with the functions of :literal:`MAD.typeid`:

.. code-block:: mad

    local is_number, is_integer, is_complex, is_vector, is_callable, is_iterable,
          is_mappable, isa_matrix, is_nil in MAD.typeid
    local vector, matrix in MAD
    print(is_number(1), is_integer(1.5), is_complex(1i))  -- true false true
    print(is_vector(vector(3)), isa_matrix(matrix(2)))    -- true true
    print(is_callable(print), is_iterable{1,2}, is_mappable{a=1}) -- true true true
    print(is_nil(nil), is_number('1'))                    -- true false

.. rubric:: Footnotes

.. [#f1] The Lua "threads" are user-level non-preemptive threads also named coroutines.
