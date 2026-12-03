Objects
=======
.. _ch.gen.obj:

The object model is of key importance as it implements many features used extensively by objects like :var:`beam`, :var:`sequence`, :literal:`mtable`, all the commands, all the elements, and the :literal:`MADX` environment. The aim of the object model is to extend the scripting language with concepts like objects, inheritance, methods, operators, deferred expressions, commands and more.

In computer science, the object model of MAD-NG is said to implement the concepts of prototypical objects, single inheritance and dynamic lookup of attributes:

	*	 A *prototypical object* is an object created from a prototype, [#f1]_ named its parent.
	*	 *Single inheritance* specifies that an object has only one direct parent.
	*	 *Dynamic lookup* means that undefined attributes are searched in the parents at *each* read.

A prototype represents the default state and behavior, and new objects can reuse part of the knowledge stored in the prototype by inheritance, or by defining how the new object differs from the prototype. Because any object can be used as a prototype, this approach holds some advantages for representing default knowledge, and incrementally and dynamically modifying them.

Creation
--------

The creation of a new object requires to hold a reference to its parent, i.e. the prototype, which indeed will create the child and return it as if it were returned from a function:

.. code-block::

	local object in MAD
	local obj = object { }

The special *root object* :literal:`object` from the :literal:`MAD` environment is the parent of *all* objects, including elements, sequences, TFS tables and commands. It provides by inheritance the methods needed to handle objects, environments, and more. In this minimalist example, the created object has :literal:`object` as parent, so it is the simplest object that can be created.

It is possible to name immutably an object during its creation:

.. code-block::
	
	local obj = object 'myobj' { }
	print(obj.name) -- display: myobj


Here, [#f2]_ :literal:`obj` is the variable holding the object while the *string* :var:`'myobj'` is the name of the object. It is important to distinguish well the variable that holds the *object* from the object's name that holds the *string*, because they are very often named the same.

It is possible to define attributes during object creation or afterward:

.. code-block::
	
	local obj = object 'myobj' { a=1, b='hello' }
	obj.c = { d=5 } -- add a new attribute c
	print(obj.name, obj.a, obj.b, obj.c.d)  -- display: myobj 1 hello 5


Constructors
""""""""""""

The previous object creation can be done equivalently using the prototype as a constructor:

.. code-block::
	
	local obj = object('myobj',{ a=1, b='hello' })

An object constructor expects two arguments, an optional *string* for the name, and a required *table* for the attributes placeholder, optionally filled with initial attributes. The table is used to create the object itself, so it cannot be reused to create a different object:

.. code-block::
	
	local attr = { a=1, b='hello' }
	local obj1 = object('obj1',attr) -- ok
	local obj2 = object('obj2',attr) -- runtime error, attr is already used.


The following objects creations are all semantically equivalent but use different syntax that may help to understand the creation process and avoid runtime errors:

.. code-block::
	
	-- named objects:
	local nobj = object 'myobj'  { }  -- two stages creation.
	local nobj = object 'myobj' ({ }) -- idem.
	local nobj = object('myobj') { }  -- idem.
	local nobj = object('myobj')({ }) -- idem.
	local nobj = object('myobj', { }) -- one stage creation.
	-- unnamed objects:
	local uobj = object   { }         -- one stage creation.
	local uobj = object  ({ })        -- idem.
	local uobj = object() { }         -- two stages creation.
	local uobj = object()({ })        -- idem.
	local uobj = object(nil,{ })      -- one stage creation.


Incomplete objects
""""""""""""""""""

The following object creation shows how the two stage form can create an incomplete object that can only be used to complete its construction:

.. code-block::
	
	local obj = object 'myobj'   -- obj is incomplete, table is missing
	print(obj.name)              -- runtime error.
	obj = obj { }                -- now obj is complete.
	print(obj.name)              -- display: myobj

Any attempt to use an incomplete object will trigger a runtime error with a message like: 

.. code-block:: console
	
	file:line: forbidden read access to incomplete object.

or 

.. code-block:: console
	
	file:line: forbidden write access to incomplete object.

depending on the kind of access.


Classes
"""""""

An object used as a prototype to create new objects becomes a *class*, and a class cannot change, add, remove or override its operators. This restriction ensures the behavioral consistency between the children after their creation, while new methods can still be added and are inherited by the children. An object qualified as *final* cannot create instances and therefore cannot become a class.

Identification
""""""""""""""

The :literal:`object` module extends the :doc:`typeid <mad_mod_types>` module with the :func:`is_object(a)` *function*, which returns :const:`true` if its argument :literal:`a` is an object, :const:`false` otherwise:

.. code-block::
	
	local object in MAD
	local is_object in MAD.typeid
	print(is_object(object), is_object(object{}), is_object{})
	-- display: true  true  false

It is possible to know the objects qualifiers using the appropriate methods: 

.. code-block::
	
	print(object:is_class(), object:is_final(), object:is_readonly())
	-- display: true  false  true


Customizing creation
""""""""""""""""""""

During the creation process of objects, the special method :literal:`__init(self)` of the parent is invoked if it exists, with the newly created object as its sole argument to let the parent finalize or customize its initialization *before* it is returned. This mechanism is used by commands to run their :meth:`:exec()` *method* during their creation.

Inheritance
-----------

The object model allows to build tree-like inheritance hierarchy by creating objects from classes, themselves created from other classes, and so on until the desired hierarchy is modeled. The example below shows an excerpt of the taxonomy of the elements as implemented by the :doc:`element <mad_gen_elements>` module, with their corresponding depth levels in comment:

.. code-block::
	
	local object in MAD                    -- depth level 1
	local element = object           {...} -- depth level 2
	
	local drift_element = element    {...} -- depth level 3
	local instrument = drift_element {...} -- depth level 4
	local monitor  = instrument      {...} -- depth level 5
	local hmonitor = monitor         {...} -- depth level 6
	local vmonitor = monitor         {...} -- depth level 6
	
	local thick_element = element    {...} -- depth level 3
	local tkicker = thick_element    {...} -- depth level 4
	local kicker  = tkicker          {...} -- depth level 5
	local hkicker = kicker           {...} -- depth level 6
	local vicker  = kicker           {...} -- depth level 6


Reading attributes
""""""""""""""""""

Reading an attribute not defined in an object triggers a recursive dynamic lookup along the chain of its parents until it is found or the root :literal:`object` is reached. Reading an object attribute defined as a *function* automatically evaluates it with the object passed as the sole argument and the returned value is forwarded to the reader as if it were the attribute's value. When the argument is not used by the function, it becomes a *deferred expression* that can be defined directly with the operator :literal:`:=` as explained in the section :ref:`ssec.defexpr`. This feature allows to use attributes holding values and functions the same way and postpone design decisions, e.g. switching from simple value to complex calculations without impacting the users side with calling parentheses at every use.

The following example is similar to the second example of the section :ref:`ssec.defexpr`, and it must be clear that :literal:`fun` must be explicitly called to retrieve the value despite that its definition is the same as the attribute :literal:`v2`.

.. code-block::
	
	local var = 10
	local fun = \-> var -- here := is invalid
	local obj = object { v1 := var, v2 =\-> var, v3 = var }
	print(obj.v1, obj.v2, obj.v3, fun()) -- display: 10 10 10 10
	var = 20
	print(obj.v1, obj.v2, obj.v3, fun()) -- display: 20 20 10 20


Writing attributes
""""""""""""""""""

Writing to an object uses direct access and does not involve any lookup. Hence setting an attribute with a non-\ :const:`nil` value in an object hides its definition inherited from the parents, while setting an attribute with :const:`nil` in an object restores the inheritance lookup:

.. code-block::
	
	local obj1 = object { a=1, b='hello' }
	local obj2 = obj1 { a=\s-> s.b..' world' }
	print(obj1.a, obj2.a) -- display: 1 hello world
	obj2.a = nil
	print(obj1.a, obj2.a) -- display: 1 1

This property is extensively used by commands to specify their attributes default values or to rely on other commands attributes default values, both being overridable by the users.

It is forbidden to write to a read-only object or to a read-only attribute. The former is set using the :meth:`:set_readonly` *method*, while the latter corresponds to an attribute with a name that starts by :literal:`__`, i.e. two underscores, already set in the object: such attributes can be written only once.

Class instances
"""""""""""""""

To determine if an object is an instance of a given class, use the :meth:`:is_instanceOf` *method*:

.. code-block::
	
	local hmonitor, instrument, element in MAD.element
	print(hmonitor:is_instanceOf(instrument)) -- display: true

To get the list of *public* attributes of an instance, use the :meth:`:get_varkeys` *method*:

.. code-block::
	
	for _,a in ipairs(hmonitor:get_varkeys()) do print(a) end
	for _,a in ipairs(hmonitor:get_varkeys(object)) do print(a) end
	for _,a in ipairs(hmonitor:get_varkeys(instrument)) do print(a) end
	for _,a in ipairs(element:get_varkeys()) do print(a) end

The code snippet above lists the names of the attributes set by:

	*	 the object :literal:`hmonitor` (only).
	*	 the objects in the hierarchy from :literal:`hmonitor` to :literal:`object` included.
	*	 the objects in the hierarchy from :literal:`hmonitor` to :literal:`instrument` included.
	*	 the object :var:`element` (only), the root of all elements.


Examples
""""""""

.. _fig.gen.objmod:
.. figure:: fig/objmod-lookup-crop.png
	:align: center
	
	Object model and inheritance.

:numref:`fig.gen.objmod` summarizes inheritance and attributes lookup with arrows and colors, which are reproduced by the example hereafter:

.. code-block::
	
	local element, quadrupole in MAD.element    -- kind
	local mq  = quadrupole 'mq'  { l  =  2.1  } -- class
	local qf  = mq         'qf'  { k1 =  0.05 } -- circuit
	local qd  = mq         'qd'  { k1 = -0.06 } -- circuit
	local qf1 = qf         'qf1' {}             -- element
	-- ... more elements
	print(qf1.k1)                    -- display: 0.05 (lookup)
	qf.k1 = 0.06                     -- update strength of 'qf' circuit
	print(qf1.k1)                    -- display: 0.06 (lookup)
	qf1.k1 = 0.07                    -- set strength of 'qf1' element
	print(qf.k1, qf1.k1)             -- display: 0.06 0.07 (no lookup)
	qf1.k1 = nil                     -- cancel strength of 'qf1' element
	print(qf1.k1, qf1.l)             -- display: 0.06 2.1 (lookup)
	print(#element:get_varkeys())    -- display: 13 (number of attributes of element)

The element :literal:`quadrupole` provided by the :doc:`element <mad_gen_elements>` module is the father of the objects created on its left. The *black arrows* show the user defined hierarchy of object created from and linked to the :literal:`quadrupole`. The main quadrupole :literal:`mq` is a user class representing the physical element, e.g. defining a length, and used to create two new classes, a focusing quadrupole :literal:`qf` and a defocusing quadrupole :literal:`qd` to model the circuits, e.g. hold the strength of elements connected in series, and finally the real individual elements :literal:`qf1`, :literal:`qd1`, :literal:`qf2` and :literal:`qd2` that will populate the sequence. A tracking command will request various attributes when crossing an element, like its length or its strength, leading to lookup of different depths in the hierarchy along the *red arrow*. A user may also write or overwrite an attribute at different level in the hierarchy by accessing directly to an element, as shown by the *purple arrows*, and mask an attribute of the parent with the new definitions in the children. The construction shown in this example follows the *separation of concern* principle and it is still highly reconfigurable although it does not contain any deferred expression or lambda function.

Attributes
----------

New attributes can be added to objects using the dot operator :literal:`.` or the indexing operator :literal:`[]` as for tables. Attributes with non-*string* keys are considered as private. Attributes with *string* keys starting by two underscores are considered as private and read-only once set, i.e. they can be written only once, usually during creation:

.. code-block::
	
	mq.comment = "Main Arc Quadrupole"
	print(qf1.comment)      -- display: Main Arc Quadrupole
	local qf2 = qf { __k1=0.01 }  -- ok, set during creation
	qf.__k1 = 0.01          -- ok, first write
	qf.__k1 = 0.02          -- error, already set



The root :literal:`object` provides the following attributes:

**name**
	 A *lambda* returning the name of the object, i.e. the *string* given at its creation, or the name of its parent by inheritance if none was given.

**parent**
	 A *lambda* returning a *reference* to the parent *object*.

**self**
	 A *lambda* returning a *reference* to the object itself.


**Warning**: the private and read-only attributes with names starting by two underscores, present in all objects as part of the object model, should *never be used, set or changed*; breaking this rule would lead to an *undefined behavior*.

Methods
-------

New methods can be added to objects, including classes, using the :literal:`:set_methods(set)` *method* with :literal:`set` being the *set* of methods to add as in the following example:

.. code-block::
	
	sequence :set_methods {
	  name_of   = name_of,
	  index_of  = index_of,
	  range_of  = range_of,
	  length_of = length_of,
	  ...
	}

where the keys are the names of the added methods and their values must be a *callable* accepting the object itself, i.e. :literal:`self`, as their first argument.


The root :literal:`object` provides the following methods:

**is_final**
	 A *method*	:literal:`()` returning a *boolean* telling if the object is final, i.e. cannot have instance.

**is_class**
	 A *method*	:literal:`()` returning a *boolean* telling if the object is a *class*, i.e. had/has an instance.

**is_readonly**
	 A *method*	:literal:`()` returning a *boolean* telling if the object is read-only, i.e. attributes cannot be changed.

**is_instanceOf**
	 A *method*	:literal:`(cls)` returning a *boolean* telling if :literal:`self` is an instance of :literal:`cls`.

**set_final**
	 A *method*	:literal:`([a])` returning :literal:`self` set as final if :literal:`a ~= false` or non-final.

**set_readonly**
	 A *method*	:literal:`([a])` returning :literal:`self` set as read-only if :literal:`a ~= false` or read-write.

**same**
	 A *method*	:literal:`([name])` returning a new object with the same parent and operators as :literal:`self` but no attributes, and named after the *string* :literal:`name` (default: the name of :literal:`self`).

**copy**
	 A *method*	:literal:`([name])` returning a copy of :literal:`self` and named after the *string* :literal:`name` (default: the name of :literal:`self`). The private attributes are not copied, e.g. the final, class or read-only qualifiers are not copied.

**get_varkeys**
	 A *method*	:literal:`([cls], [nofun])` returning both, the *list* of the non-private attributes of :literal:`self` down to :literal:`cls` (default: :literal:`self`) included, and the *set* of their keys in the form of pairs (*key*, *key*). The methods are excluded unless :literal:`nofun == false`.

**get_variables**
	 A *method*	:literal:`(lst, [set], [noeval])` returning a *set* containing the pairs (*key*, *value*) of the attributes listed in :literal:`lst`. If :literal:`set` is provided, it will be used to store the pairs. If :literal:`noeval == true`, the functions are not evaluated. The full *list* of attributes can be retrieved from :literal:`get_varkeys`. Shortcut :literal:`getvar`.

**set_variables**
	 A *method*	:literal:`(set, [override])` returning :literal:`self` with the attributes set to the pairs (*key*, *value*) contained in :literal:`set`. If :literal:`override ~= true`, the read-only attributes (with *key* starting by :literal:`"__"`) cannot be updated. Shortcut :literal:`setvar`.

**copy_variables**
	 A *method*	:literal:`(set, [lst], [override])` returning :literal:`self` with the attributes listed in :literal:`lst` set to the pairs (*key*, *value*) contained in :literal:`set`. If :literal:`lst` is not provided, it is replaced by :literal:`self.__attr`. If :literal:`set` is an *object* and :literal:`lst.noeval` exists, it is used as the list of attributes to copy without function evaluation.\ [#f3]_ If :literal:`override ~= true`, the read-only attributes (with *key* starting by :literal:`"__"`) cannot be updated. Shortcut :literal:`cpyvar`.

**wrap_variables**
	 A *method*	:literal:`(set, [override])` returning :literal:`self` with the attributes wrapped by the pairs (*key*, *value*) contained in :literal:`set`, where the *value* must be a *callable* :literal:`(a)` that takes the attribute (as a callable) and returns the wrapped *value*. If :literal:`override ~= true`, the read-only attributes (with *key* starting by :literal:`"__"`) cannot be updated.

	The following example shows how to convert the length :var:`l` of an RBEND from cord to arc, [#f4]_ keeping its strength :var:`k0` to be computed on the fly:

	.. code-block::
		
		local cord2arc in MAD.gmath
		local rbend    in MAD.element
		local pi       in math
		local printf   in MAD.utility
		local rb = rbend 'rb' { angle=pi/10, l=2, k0=\s -> s.angle/s.l }
		printf("l=%.5f, k0=%.5f\n", rb.l, rb.k0) -- l=2.00000, k0=0.15708
		rb:wrap_variables { l=\l -> \s -> cord2arc(l(),s.angle) } -- RBARC
		printf("l=%.5f, k0=%.5f\n", rb.l, rb.k0) -- l=2.00825, k0=0.15643
		rb.angle = pi/20 -- update angle
		printf("l=%.5f, k0=%.5f\n", rb.l, rb.k0) -- l=2.00206, k0=0.07846

	The method converts non-\ *callable* attributes into callables automatically to simplify the user-side, i.e. :literal:`l()` can always be used as a *callable* whatever its original form was. At the end, :var:`k0` and :var:`l` are computed values and updating :var:`angle` affects both as expected.

**clear_variables**
	 A *method*	:literal:`()` returning :literal:`self` after setting all non-private attributes to :const:`nil`, except the *list* part.

**clear_array**
	 A *method*	:literal:`()` returning :literal:`self` after setting the array slots to :const:`nil`, i.e. clear the *list* part.

**clear_all**
	 A *method*	:literal:`()` returning :literal:`self` after clearing the object except its private attributes.

**set_methods**
	 A *method*	:literal:`(set, [override])` returning :literal:`self` with the methods set to the pairs (*key*, *value*) contained in :literal:`set`, where *key* must be a *string* (the method's name) and *value* must be a *callable* (the method itself). If :literal:`override ~= true`, the read-only methods (with *key* starting by :literal:`"__"`) cannot be updated.

**set_metamethods**
	 A *method*	:literal:`(set, [override])` returning :literal:`self` with the operators set to the pairs (*key*, *value*) contained in :literal:`set`, where *key* must be a *string* (the name of the operator, e.g. :literal:`__len`) and *value* must be a *callable*, see :ref:`Operators <ch.gen.obj>`. If :literal:`override == false`, the operators cannot be updated. Classes cannot update their operators.

**insert**
	 A *method*	:literal:`([idx], a)` returning :literal:`self` after inserting :literal:`a` at the position :literal:`idx` (default: :literal:`#self+1`) and shifting up the items at positions :literal:`idx..`.

**remove**
	 A *method*	:literal:`([idx])` returning the *value* removed at the position :literal:`idx` (default: :literal:`#self`) and shifting down the items at positions :literal:`idx..`.

**move**
	 A *method*	:literal:`(idx1, idx2, idxto, [dst])` returning the destination object :literal:`dst` (default: :literal:`self`) after moving the items from :literal:`self` at positions :literal:`idx1..idx2` to :literal:`dst` at positions :literal:`idxto..`. The destination range can overlap with the source range.

**sort**
	 A *method*	:literal:`([cmp])` returning :literal:`self` after sorting in-place its *list* part using the ordering *callable* (:literal:`cmp(ai, aj)`) (default: :literal:`"<"`), which must define a partial order over the items. The sorting algorithm is not stable.

**bsearch**
	 A *method*	:literal:`(a, [cmp], [low], [high])` returning the lowest index :literal:`idx` in the range specified by :literal:`low..high` (default: :literal:`1..#self`) from the **ordered** *list* of :literal:`self` that compares :const:`true` with item :literal:`a` using the *callable* (:literal:`cmp(a, self[idx])`) (default: :literal:`"<="` for ascending, :literal:`">="` for descending), or :literal:`high+1`. In the presence of multiple equal items, :literal:`"<="` (resp. :literal:`">="`) will return the index of the first equal item while :literal:`"<"` (resp. :literal:`">"`) the index next to the last equal item for ascending (resp. descending) order. [#f5]_ 

**lsearch**
	 A *method*	:literal:`(a, [cmp], [low], [high])` returning the lowest index :literal:`idx` in the range specified by :literal:`low..high` (default: :literal:`1..#self`) from the *list* of :literal:`self` that compares :const:`true` with item :literal:`a` using the *callable* (:literal:`cmp(a, self[idx])`) (default: :literal:`"=="`), or :literal:`high+1`. In the presence of multiple equal items in an ordered *list*, :literal:`"<="` (resp. :literal:`">="`) will return the index of the first equal item while :literal:`"<"` (resp. :literal:`">"`) the index next to the last equal item for ascending (resp. descending) order. [#f5]_

**get_flags**
	 A *method*	:literal:`()` returning the flags of :literal:`self`. The flags are not inherited nor copied.

**set_flags**
	 A *method*	:literal:`(flgs)` returning :literal:`self` after setting the flags determined by :literal:`flgs`.

**clear_flags**
	 A *method*	:literal:`(flgs)` returning :literal:`self` after clearing the flags determined by :literal:`flgs`.

**test_flags**
	 A *method*	:literal:`(flgs)` returning a *boolean* telling if all the flags determined by :literal:`flgs` are set.

**open_env**
	 A *method*	:literal:`([ctx])` returning :literal:`self` after opening an environment, i.e. a global scope, using :literal:`self` as the context for :literal:`ctx` (default: :const:`1`). The argument :literal:`ctx` must be either a *function* or a *number* defining a call level :math:`\geq 1`.

**close_env**
	 A *method*	:literal:`()` returning :literal:`self` after closing the environment linked to it. Closing an environment twice is safe.

**load_env**
	 A *method*	:literal:`(loader)` returning :literal:`self` after calling the :literal:`loader`, i.e. a compiled chunk, using :literal:`self` as its environment. If the loader is a *string*, it is interpreted as the filename of a script to load, see functions :literal:`load` and :literal:`loadfile` in `Lua 5.2 <https://github.com/MethodicalAcceleratorDesign/MAD-NG.docs/blob/master/lua52-refman-madng.pdf>`_ §6.1 for details.

**dump_env**
	 A *method*	:literal:`()` returning :literal:`self` after dumping its content on the terminal in the raw form of pairs (*key*, *value*), including content of table and object *value*, useful for debugging environments.

**is_open_env**
	 A *method*	:literal:`()` returning a *boolean* telling if :literal:`self` is an open environment.

**rawdump**
	 A *method*	:literal:`()` dumping on the terminal the raw content of :literal:`self`, i.e. its own attributes and operators, useful for debugging.

**raw_len**
	 A *method*	:literal:`()` returning the *number* of items in the *list* part of the object. This method should not be confused with the native *function* :literal:`rawlen`.

**raw_get**
	 A *method*	:literal:`(key)` returning the *value* of the attribute :var:`key` without *lambda* evaluation nor inheritance lookup. This method should not be confused with the native *function* :literal:`rawget`.

**raw_set**
	 A *method*	:literal:`(key, val)` setting the attribute :var:`key` to the *value* :var:`val`, bypassing all guards of the object model. This method should not be confused with the native *function* :literal:`rawset`. **Warning**: use this dangerous method at your own risk!

**var_get**
	 A *method*	:literal:`(key)` returning the *value* of the attribute :var:`key` without *lambda* evaluation.

**var_set**
	 A *method*	:literal:`(key, val)` setting the attribute :var:`key` of the object to the *value* :var:`val` as :literal:`obj.key = val`, also for the keys starting by :literal:`__` already set. It raises an error if the object is readonly.

**var_val**
	 A *method*	:literal:`(key, val)` returning the *value* :var:`val` of the attribute :var:`key` with *lambda* evaluation. This method is the complementary of :literal:`var_get`, i.e. :literal:`__index` :math:`\equiv` :literal:`var_val` :math:`\circ` :literal:`var_get`.

**dumpobj**
	 A *method*	:literal:`([fname], [cls], [patt], [noeval])` return :literal:`self` after dumping its non-private attributes in file :literal:`fname` (default: :literal:`stdout`) in a hierarchical form down to :literal:`cls`. If the *string* :literal:`patt` is provided, it filters the names of the attributes to dump. If :literal:`fname == '-'`, the dump is returned as a *string* in place of :literal:`self`. The *logical* :literal:`noeval` prevents the evaluation the deferred expressions and reports the functions addresses instead. In the output, :literal:`self` and its parents are displayed indented according to their inheritance level, and preceded by a :literal:`+` sign. The attributes overridden through the inheritance are tagged with :math:`n` :literal:`*` signs, where :math:`n` corresponds to the number of overrides since the first definition.

Operators
---------

The root :literal:`object` defines the behavior of the following operators and functions for all objects:

**#obj**
	 The length operator returns the size of the *list* part of the object, or of its first parent that has one if the object has none.

**obj([name], tbl)**
	 The call operator creates an instance of the object from the optional *string* :literal:`name` and the *table* :literal:`tbl`, i.e. the object is used as a constructor, see :ref:`Creation <ch.gen.obj>`. The parent may finalize the new instance before it is returned, e.g. the commands run their :meth:`:exec()` *method*.

**obj[key]**
	 The indexing operator returns the *value* of the attribute :literal:`key` after the inheritance lookup and the evaluation of the functions, see :ref:`Reading attributes <ch.gen.obj>`.

**obj[key] = val**
	 The assignment operator sets the attribute :literal:`key` to :literal:`val` in the object itself, see :ref:`Writing attributes <ch.gen.obj>`.

**pairs(obj)**, **ipairs(obj)**
	 The functions :literal:`pairs` and :literal:`ipairs` iterate over the attributes set in the object itself with *string* or *number* keys (private attributes and *list* part included) and over its *list* part, respectively, without inheritance lookup nor evaluation of the functions. Use :meth:`:get_varkeys` to list the public attributes.

**tostring(obj)**
	 The function :literal:`tostring` returns a *string* describing succinctly the object, i.e. its kind (:literal:`object` or e.g. the kind of an element), its name and its address.

New objects can define or extend the behavior of operators with the method :meth:`:set_metamethods`, where the keys are the names of the operators prefixed by two underscores, e.g. :literal:`__len`, :literal:`__tostring`, :literal:`__add`, and their values must be a *callable* accepting the object itself, i.e. ``self``, as their first argument. Classes cannot set new operators.

Flags
-----
.. _sec.obj.flgs:

The object model uses *flags* to qualify objects, like *class*-object, *final*-object and *readonly*-object. The difference with *boolean* attributes is that flags are *not* inherited nor copied.
The flags of objects are managed by the methods :meth:`:get_flags`, :meth:`:set_flags`, :meth:`:clear_flags` and :meth:`:test_flags`. Methods like :meth:`:is_class`, :meth:`:is_final` and :meth:`:is_readonly` are roughly equivalent to call the method :meth:`:test_flags` with the corresponding (private) flag as argument. Note that functions from the :func:`typeid` module that check for types or kinds, like :func:`is_object` or :func:`is_beam`, never rely on flags because types and kinds are not qualifiers.

From the technical point of view, flags are encoded into a 32-bit integer and the object model uses the protected bits 29-31, hence bits 0-28 are free of use. Object flags can be used and extended by other modules introducing their own flags, like the :var:`element` module that relies on bits 0-5 used by many commands. In practice, the bit index does not need to be known and should not be used directly but through its name to abstract its value.

Environments
------------

The object model allows to transform an object into an environment; in other words, a global workspace for a given context, i.e. scope. Objects-as-environments are managed by the methods :literal:`open_env`, :literal:`close_env`, :literal:`load_env`, :literal:`dump_env` and :func:`is_open_env`.
Things defined in this workspace will be stored in the object, and accessible from outside using the standard ways to access object attributes. The global variables of MAD are not visible in the environment unless the object provides them (e.g. :literal:`print` must be a local variable or an attribute):

.. code-block::
	
	local object in MAD
	local one = 1
	local obj = object { a:=one } -- obj with 'a' defined
	-- local a = 1                -- see explication below
	
	obj:open_env()                -- open environment
	b = 2                         -- obj.b defined
	c =\ -> a..":"..b             -- obj.c defined
	obj:close_env()               -- close environment
	
	print(obj.a, obj.b, obj.c)    -- display: 1   2   1:2
	one = 3
	print(obj.a, obj.b, obj.c)    -- display: 3   2   3:2
	obj.a = 4
	print(obj.a, obj.b, obj.c)    -- display: 4   2   4:2

Uncommenting the line :literal:`local a = 1` would change the last displayed column to :literal:`1:2` for the three prints because the *lambda* defined for :literal:`obj.c` would capture the local :literal:`a` as it would exist in its scope. As seen above, once the environment is closed, the object still holds the variables as attributes.

The :doc:`MADX <mad_gen_madx>` environment is an object that relies on this feature to load MAD-X lattices, their settings and their "business logic", and provides functions, constants and elements to mimic the behavior of the global workspace of MAD-X.

Verified properties
-------------------

The attributes used as strengths by the commands follow the rules of the objects, checked on a FODO cell (protons of 10 GeV):

- **Deferred expressions:** a quadrupole of the family :expr:`qf = quadrupole 'qf' { l=1, k1 := v.kf }` follows the knob. After :expr:`v.kf = 0.31`, :var:`twiss` gives the same tune as a quadrupole with :literal:`k1=0.31` bit for bit, without rebuilding the sequence. This is what :var:`match` relies on.
- **Inheritance:** a child of the family takes the value of the knob (0.29 after :expr:`v.kf = 0.29`), while a child with its own :literal:`k1=0.25` keeps it. Setting a number on the family, e.g. :expr:`qf.k1 = 0.28`, replaces its expression: the children without their own value take 0.28 and no longer follow the knob.
- **Functions:** a *lambda* attribute is evaluated with the object that reads it, e.g. :expr:`k1 = \s -> 0.1/s.l` gives 0.05 for the parent with :literal:`l=2` and 0.025 for a child with :literal:`l=4`.

.. rubric:: Footnotes

.. [#f1] Objects are not clones of prototypes, they share states and behaviors with their parents but do not hold copies.
.. [#f2] This syntax for creating objects eases the lattices translation from MAD-X to MAD-NG.
.. [#f3] This feature is used to setup a command from another command, e.g. :var:`track` from :var:`twiss`
.. [#f4] This approach is safer than the volatile option :literal:`RBARC` of MAD-X.
.. [#f5] :literal:`bsearch` and :literal:`lsearch` stand for binary (ordered) search and linear (unordered) search respectively.
