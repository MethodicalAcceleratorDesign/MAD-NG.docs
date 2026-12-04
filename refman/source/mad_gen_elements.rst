Elements
========
.. _ch.gen.elems:

The :var:`element` object is the *root object* of all elements used to model particle accelerators, including sequences and drifts. It provides most default values inherited by all elements.

The :var:`element` module extends the :doc:`typeid <mad_mod_types>` module with the :func:`is_element` *function*, which returns :const:`true` if its argument is an :var:`element` object, :const:`false` otherwise.

.. _sec.elm.taxonomy:

Taxonomy
--------

The classes defined by the :var:`element` module are organized according to the kinds and the roles of their instances. The classes defining the kinds are:

**thin**
	 The *thin* elements have zero-length and their physics does not depend on it, i.e. the attribute :var:`l` is discarded or forced to zero in the physics.

**thick**
	 The *thick* elements have a length and their physics depends on it. Elements like :var:`sbend`, :var:`rbend`, :var:`wiggler` and :var:`solenoid` (except with the model :literal:`"DKD"` and a positive :literal:`lrad`, then tracked as a thin solenoid) trigger a runtime error if they have zero-length, and :var:`assembly` requires a positive length. Other thick elements will accept to have zero-length for compatibility with MAD-X [#f1]_ , but their physics will have to be adjusted. [#f2]_ 

**drift**
	 The *drift* elements have a length with a :literal:`drift`-like physics if :math:`l\geq` :var:`minlen` [#f3]_ otherwise they are discarded or ignored. Any space between elements with a length :math:`l\geq` :var:`minlen` is represented by an :var:`implicit` drift created on need by the :math:`s`-iterator of sequences and discarded afterward.

**patch**
	 The *patch* elements have zero-length and the purpose of their physics is to change the reference frame.

**extrn**
	 The *extern* elements are never part of sequences. If they are present in a sequence definition, they are expanded and replaced by their content, i.e. stay external to the lattice.

**specl**
	 The *special* elements have special roles like *marking* places (i.e. :var:`marker`) or *branching* sequences (i.e. :var:`slink`).

These classes are not supposed to be used directly, except for extending the hierarchy defined by the :var:`element` module and schematically reproduced hereafter to help users understand:

.. code-block:: lua
	
	thin_element = element  'thin_element' { is_thin    = true }
	thick_element = element 'thick_element' { is_thick   = true }
	drift_element = element 'drift_element' { is_drift   = true }
	patch_element = element 'patch_element' { is_patch   = true }
	extrn_element = element 'extrn_element' { is_extern  = true }
	specl_element = element 'specl_element' { is_special = true }
	
	sequence    = extrn_element 'sequence'    { }
	assembly    = extrn_element 'assembly'    { }
	bline       = extrn_element 'bline'       { }
	
	marker      = specl_element 'marker'      { }
	slink       = specl_element 'slink'       { }
	
	drift       = drift_element 'drift'       { }
	collimator  = drift_element 'collimator'  { }
	instrument  = drift_element 'instrument'  { }
	placeholder = drift_element 'placeholder' { }
	
	sbend       = thick_element 'sbend'       { }
	rbend       = thick_element 'rbend'       { }
	quadrupole  = thick_element 'quadrupole'  { }
	sextupole   = thick_element 'sextupole'   { }
	octupole    = thick_element 'octupole'    { }
	decapole    = thick_element 'decapole'    { }
	dodecapole  = thick_element 'dodecapole'  { }
	solenoid    = thick_element 'solenoid'    { }
	tkicker     = thick_element 'tkicker'     { }
	wiggler     = thick_element 'wiggler'     { }
	elseparator = thick_element 'elseparator' { }
	rfcavity    = thick_element 'rfcavity'    { }
	ackicker    = thick_element 'ackicker'    { }
	wire        = thick_element 'wire'        { }
	linmap      = thick_element 'linmap'      { }
	genmap      = thick_element 'genmap'      { }
	
	beambeam    = thin_element  'beambeam'    { }
	multipole   = thin_element  'multipole'   { }
	nllens      = thin_element  'nllens'      { }
	
	xrotation   = patch_element 'xrotation'   { }
	yrotation   = patch_element 'yrotation'   { }
	srotation   = patch_element 'srotation'   { }
	translate   = patch_element 'translate'   { }
	changeref   = patch_element 'changeref'   { }
	changedir   = patch_element 'changedir'   { }
	changenrj   = patch_element 'changenrj'   { }
	
	-- specializations
	rfmultipole = rfcavity      'rfmultipole' { }
	crabcavity  = rfmultipole   'crabcavity'  { }
	
	monitor     = instrument     'monitor'    { }
	hmonitor    = monitor       'hmonitor'    { }
	vmonitor    = monitor       'vmonitor'    { }
	
	kicker      = tkicker        'kicker'     { }
	hkicker     =  kicker       'hkicker'     { }
	vkicker     =  kicker       'vkicker'     { }
	
	hackicker   = ackicker      'hackicker'   { }
	vackicker   = ackicker      'vackicker'   { }


All the classes above define the attributes :expr:`kind = name` and :func:`is_name = true` where :var:`name` corresponds to the class name, while the root :var:`element` defines only :expr:`kind = 'element'`, use the *function* :func:`is_element` instead. These attributes help to identify the kind and the role of an element as shown in the following code excerpt:

.. code-block:: lua
	
	local drift, hmonitor, sequence in MAD.element
	local is_element in MAD.typeid
	local dft = drift    {}
	local bpm = hmonitor {}
	local seq = sequence {}
	print(dft.kind)              -- display: drift
	print(dft.is_drift)          -- display: true
	print(dft.is_drift_element)  -- display: true
	print(bpm.kind)              -- display: hmonitor
	print(bpm.is_hmonitor)       -- display: true
	print(bpm.is_monitor)        -- display: true
	print(bpm.is_instrument)     -- display: true
	print(bpm.is_drift_element)  -- display: true
	print(is_element(bpm))       -- display: true
	print(bpm.is_drift)          -- display: true
	print(bpm.is_thick_element)  -- display: nil (not defined = false)
	print(seq.kind)              -- display: sequence
	print(is_element(seq))       -- display: true
	print(seq.is_extrn_element)  -- display: true
	print(seq.is_thick_element)  -- display: nil (not defined = false)

Attributes
----------

The :var:`element` *object* provides the following attributes:

**l**
	 A *number* specifying the physical length of the element on the design orbit [m]. (default: :const:`0`).

**lrad**
	 A *number* specifying the field length of the element on the design orbit considered by the radiation [m]. (default: :expr:`lrad = \\s -> s.l`).

**angle**
	 A *number* specifying the bending angle :math:`\alpha` of the element [rad]. A positive angle represents a bend to the right, i.e. a :math:`-y`-rotation towards negative x values. (default: :const:`0`).

**tilt**
	 A *number* specifying the physical tilt of the element [rad]. All the physical quantities defined by the element are in the tilted frame, except :var:`misalign` that comes first when tracking through an element, see the :doc:`track <mad_cmd_track>` command for details. (default: :const:`0`).

**model**
	 A *string* specifying the integration model :literal:`"DKD"` or :literal:`"TKT"` to use when tracking through the element and overriding the command attribute, see the :doc:`track <mad_cmd_track>` command for details. (default: :const:`false`, i.e. :literal:`cmd.model`).

**method**
	 A *number* specifying the integration order 1 to 8 (odd orders rounded to the next even order), or a *string* specifying a special method, to use when tracking through the element and overriding the command attribute, see the :doc:`track <mad_cmd_track>` command for details. (default: :const:`false`, i.e. :literal:`cmd.method`).

**nslice**
	 A *number* specifying the number of slices (of equal lengths), or a *list* of the fractions of the length of the slices, of sum 1, or a *callable* :literal:`(elm, mflw, lw)` returning one of the two previous specifications, to use when tracking through the element and overriding the command attribute, see the :doc:`survey <mad_cmd_survey>` or the :doc:`track <mad_cmd_track>` commands for details. (default: :const:`false`, i.e. :literal:`cmd.nslice`).

**secnmul**
	 A *number* specifying the number of curved multipoles of the bending elements or a strategy (:const:`-1` or :const:`-2`), overriding the command attribute, see the :doc:`track <mad_cmd_track>` command for details. (default: :const:`false`, i.e. :literal:`cmd.secnmul`).

**frngmax**
	 A *number* specifying the maximum multipole order of the fringe fields, overriding the command attribute. (default: :const:`false`, i.e. :literal:`cmd.frngmax`).

**refpos**
	 A *string* holding one of :literal:`"entry"`, :literal:`"centre"` or :literal:`"exit"`, or a *number* specifying a position in [m] from the start of the element, all of them resulting in an offset to subtract from the :literal:`at` attribute to find the :math:`s`-position of the element entry when inserted in a sequence, see :ref:`element positions <elpos>` for details. (default: :const:`nil` :math:`\equiv` :literal:`seq.refer`).

**aperture**
	 A *mappable* specifying aperture attributes, see :ref:`Aperture <sec.elm.aper>` for details. 
	 (default: :const:`false`, i.e. the default aperture of the command, :expr:`{kind='circle', 1}` for :var:`track`).

**apertype**
	 A *string* specifying the aperture type, see :ref:`Aperture <sec.elm.aper>` for details. 
	 (default: :expr:`\\s -> (s.aperture or {}).kind`). [#f4]_ 

**misalign**
	 A *mappable* specifying misalignment attributes, see :ref:`Misalignment <sec.elm.misalign>` for details. 
	 (default: :const:`false`)



The :var:`drift_element`, :var:`patch_element`, :var:`extrn_element` and :var:`specl_element` *objects* set :literal:`lrad` to :const:`0`. The :var:`thin_element` *object* adds the attributes :literal:`knl`, :literal:`ksl`, :literal:`dknl`, :literal:`dksl` and :literal:`ktap` described below. The :var:`thick_element` *object* adds the following multipolar and fringe fields attributes:

**knl, ksl**
	 A *list* specifying respectively the normal and skew multipolar integrated strengths of the element [m\ :math:`^{-i+1}`]. (default: :const:`{}`).

**dknl, dksl**
	 A *list* specifying respectively the normal and skew errors of the multipolar integrated strengths of the element [m\ :math:`^{-i+1}`]. (default: :const:`{}`).

**e1, e2**
	 A *number* specifying respectively the horizontal angle of the pole faces at entry and exit of the element [rad]. A positive angle goes toward inside the element, see :numref:`figsbend` and :numref:`figrbend`. A pole face parallel to the beam lets no particle pass, hence :var:`track` raises an error when it enters a bending element with an effective angle :math:`|e| \geq \pi/2`, i.e. :literal:`e1+angle/2` and :literal:`e2+angle/2` for the :var:`rbend` with a curved geometry, e.g. an :var:`rbend` of angle 0.1 is refused for :literal:`e1` of 88 degrees and accepted for 80 degrees. The check is done when the element is tracked, as its attributes can be deferred expressions. (default: :const:`0`).

**h1, h2**
	 A *number* specifying respectively the horizontal curvature of the pole faces at entry and exit of the element [m\ :math:`^{-1}`]. A positive curvature goes toward inside the element. (default: :const:`0`).

**hgap**
	 A *number* specifying half of the vertical gap at the center of the pole faces of the element [m]. (default: :const:`0`).

**fint**
	 A *number* specifying the fringe field integral at entrance of the element. (default: :const:`0`).

**fintx**
	 A *number* specifying the fringe field integral at exit of the element, :const:`false` meaning :literal:`fint`. (default: :const:`false`).

**fringe**
	 A *number* specifying the bitmask to activate fringe fields of the element, see :ref:`Flags <sec.elm.flgs>` for details. (default: :const:`0`).

**frngmax**
	 A *number* specifying the maximum order for multipolar fringe fields of the element, overriding the command attribute. (default: :const:`false`, inherited from :var:`element`, i.e. the :literal:`frngmax` of the command, :const:`2` by default).

**kill_ent_fringe**
	 A *logical* specifying to kill the entry fringe fields of the element. (default: :const:`false`).

**kill_exi_fringe**
	 A *logical* specifying to kill the exit fringe fields of the element. (default: :const:`false`).

**kill_body**
	 A *logical* specifying to skip the body of the element when tracking, i.e. only the frame changes and the fringe fields are applied. The survey skips the body too: the frame moves neither by the length nor by the angle of the body, while :math:`s` still advances by the length of the element. Hence the global trajectory (survey plus track) stays continuous, but :math:`s` is no longer the geometric abscissa after the element, see :doc:`Geometric Maps <mad_phy_geomap>`. (default: :const:`false`).

**ktap**
	 A *number* specifying the tapering factor of the element, i.e. its strengths are scaled by :math:`1+\text{ktap}` when the radiation is on, see the :doc:`taper <mad_cmd_taper>` command. (default: :const:`0`).

**f1, f2**
	 A *number* specifying quadrupolar fringe field first and second parameter of SAD. (default: :const:`0`).

**straight_field**
	 A *logical* specifying if the field (and the coils) of the element are straight (:const:`true`) or follow the curved reference of its :var:`angle` (:const:`false`): a thick multipole with an :var:`angle` is tracked and surveyed as a straight :var:`rbend` or as a :var:`sbend` respectively, with its own strengths, except a :var:`quadrupole` with a gradient in the model :literal:`'TKT'` with :literal:`straight_field=true`, tracked between the faces of the straight :var:`rbend` with its exact map. (default: :const:`true`, :const:`false` for :var:`sbend`, :var:`true_rbend` for :var:`rbend`).

Methods
-------

The :var:`element` object provides the following methods:

**select**
	 A *method*	:literal:`([flg])` to select the element for the flags :literal:`flg` (default: :literal:`selected`).

**deselect**
	 A *method*	:literal:`([flg])` to deselect the element for the flags :literal:`flg` (default: :literal:`selected`).

**is_selected**
	 A *method*	:literal:`([flg])` to test the element for the flags :literal:`flg` (default: :literal:`selected`).

**is_disabled**
	 A *method*	:literal:`()` to test if the element is *disabled*, which is equivalent to call the method :func:`is_selected(disabled)`.

**is_observed**
	 A *method*	:literal:`()` to test if the element is *observed*, which is equivalent to call the method :func:`is_selected(observed)`.

**is_implicit**
	 A *method*	:literal:`()` to test if the element is *implicit*, which is equivalent to call the method :func:`is_selected(implicit)`.


The :var:`drift_element` and :var:`thick_element` objects provide the following extra methods, see :ref:`sub-elements <sec.elm.subelm>` for details about the :literal:`sat` attribute:

**index_sat**
	 A *method*	:literal:`(sat, [cmp])` returning the lowest index :var:`idx` (starting from 1) of the first sub-element with a relative position from the element entry that compares :const:`true` with the *number* :literal:`sat` using the optional *callable* :literal:`cmp(sat, self[idx].sat)` (default: :literal:`"=="`), or :expr:`#self+1`. In the presence of multiple equal positions, :literal:`"<="` (resp. :literal:`">="`) will return the lowest index of the position while :literal:`"<"` (resp. :literal:`">"`) the lowest index next to the position for ascending (resp. descending) order.

**insert_sat**
	 A *method*	:literal:`(elm, [cmp])` returning the element after inserting the sub-element :var:`elm` at the index determined by :literal:`:index_sat(elm.sat, [cmp])` using the optional *callable* :literal:`cmp` (default: :literal:`"<"`).

**replace_sat**
	 A *method*	:literal:`(elm)` returning the replaced sub-element found at the index determined by :literal:`:index_sat(elm.sat)` by the new sub-element :literal:`elm`, or :const:`nil`.

**remove_sat**
	 A *method*	:literal:`(sat)` returning the removed sub-element found at the index determined by :literal:`:index_sat(sat)`, or :const:`nil`.

Operators
---------

The :var:`element` object provides the following operators:

**#elm**
	 The length operator returns the number of sub-elements in the *list* part of the element.

**elm1 + elm2**
	 The binary operator :literal:`+` builds a :var:`bline` object from the juxtaposition of two elements.

**n * elm**, **elm * n**
	 The binary operator :literal:`*` builds a :var:`bline` object from the repetition of an element :var:`n` times, i.e. one of the two operands must be a *number*. A negative :var:`n` also reflects the element.

**-elm**
	 The unary operator :literal:`-` builds a :var:`bline` object from the reflection of an element, i.e. reverses its orientation.

**tostring(elm)**
	 The function :literal:`tostring` returns a *string* built from the element information, e.g. :literal:`print(monitor 'bpm' {})` displays the *string* :literal:`"monitor: 'bpm' memory-address"`.

The operators overloading of elements allows to unify sequence and beamline definitions in a consistent and simple way, noting that :var:`sequence` and :var:`bline` are (external) elements too.

Elements
--------

Some elements define new attributes or override the default values provided by the *root object* :var:`element`. The following subsections describe the elements supported by MAD-NG.

Marker
""""""

The :var:`marker` element is a special element of zero length that marks a place in the sequence, e.g. an observation point, without physics. It has a single step, its exit: the actions :literal:`atentry` and :literal:`atslice` are not called, its tilt and misalignment are ignored, it gives one row in the *mtables* of :var:`track` and :var:`survey` whatever the selector of :literal:`save` (see :ref:`slice selectors <sec.track.slcsel>`), and its aperture is checked there when :literal:`aper=true`. The :var:`multipole` without strength and the :var:`nllens` and :var:`beambeam` not enabled are tracked as markers, and the sequences start and end with the markers :literal:`$start` and :literal:`$end`.

Drift, Collimator, Instrument, Placeholder
""""""""""""""""""""""""""""""""""""""""""

The :var:`drift`, :var:`collimator`, :var:`instrument` and :var:`placeholder` elements are drift elements, i.e. they are tracked as exact drifts and their aperture is checked as for the other elements, the :var:`collimator` being the natural support of an aperture (:literal:`rcollimator` and :literal:`ecollimator` in MAD-X). They define no new attribute, and the monitors inherit from :var:`instrument`. The spaces between the elements are filled by implicit drifts, see :ref:`Taxonomy <sec.elm.taxonomy>`.

SBend
"""""

The :var:`sbend` element is a sector bending magnet with a curved reference system as shown in :numref:`figsbend`. Its tracking is described in :ref:`Elements <sec.dynmap.elements>` and compared with lines of thin elements in :ref:`Lines of thin elements <sec.dynmap.thinlines>` of the chapter :doc:`Dynamic Maps <mad_phy_dynmap>`. It defines or overrides the following attributes:

**k0**
	A :literal:`number` specifying the dipolar strength of the element [:math:`\mathrm{m}^{-1}`].
	(default: :expr:`k0 = \\s -> s.angle/s.l`). [#f5]_ [#f6]_

**k0s**
	 A *number* specifying the skew dipolar strength of the element [m\ :math:`^{-1}`]. (default: :const:`0`).

**k1, k1s**
	 A *number* specifying respectively the normal and skew quadrupolar strengths of the element [m\ :math:`^{-2}`]. (default: :const:`0`).

**k2, k2s**
	 A *number* specifying respectively the normal and skew sextupolar strengths of the element [m\ :math:`^{-3}`]. (default: :const:`0`).

**fringe**
	 Set to flag :literal:`fringe.bend` to activate the fringe fields by default, see :ref:`Flags <sec.elm.flgs>` for details.

.. figure:: fig/elm_refsys_sbend.jpg
	:name: figsbend
	:align: center

	Reference system for a sector bending magnet.

RBend
"""""

The :var:`rbend` element is a rectangular bending magnet with a straight reference system as shown in :numref:`figrbend`. Its tracking is described in :ref:`Elements <sec.dynmap.elements>` and compared with lines of thin elements in :ref:`Lines of thin elements <sec.dynmap.thinlines>` of the chapter :doc:`Dynamic Maps <mad_phy_dynmap>`. It defines or overrides the following attributes:

**k0**
	A :literal:`number` specifying the dipolar strength of the element [:math:`\mathrm{m}^{-1}`].
	(default: :expr:`k0 = \\s -> s.angle/s.l`). [#f5]_ [#f6]_

**k0s**
	 A *number* specifying the skew dipolar strength of the element [m\ :math:`^{-1}`]. (default: :const:`0`).

**k1, k1s**
	 A *number* specifying respectively the normal and skew quadrupolar strengths of the element [m\ :math:`^{-2}`]. (default: :const:`0`).

**k2, k2s**
	 A *number* specifying respectively the normal and skew sextupolar strengths of the element [m\ :math:`^{-3}`]. (default: :const:`0`).

**fringe**
	 Set to flag :literal:`fringe.bend` to activate the fringe fields by default, see :ref:`Flags <sec.elm.flgs>` for details.

**straight_field**
	 A *logical* specifying if this :var:`rbend` element behaves like (:const:`false`) a :var:`sbend` element with parallel pole faces, i.e. :math:`e_1=e_2=\alpha/2` in :numref:`figsbend`, or like (:const:`true`) a rectangular bending magnet with a straight field and a straight reference system as shown in :numref:`figrbend`. (default: the value of :var:`true_rbend`, i.e. :const:`false`). With :literal:`straight_field=true`, setting :literal:`e1` (resp. :literal:`e2`) to :const:`false` (or to a value larger than :math:`2\pi` in absolute value) selects the *true parallel* rbend of PTC with :math:`e_1+e_2=\alpha`, see :doc:`Geometric Maps <mad_phy_geomap>`. [#f6]_

**true_rbend**
	 A *logical*, alias of :var:`straight_field` for the :var:`rbend` element (MAD-X, backward compatibility). (default: :const:`false`).

.. figure:: fig/elm_refsys_rbend.jpg
	:name: figrbend
	:align: center

	Reference system for a rectangular bending magnet.

Quadrupole
""""""""""

The :var:`quadrupole` element is a straight focusing element, also with a non-zero :literal:`angle`, which bends the reference but not the field (:literal:`straight_field=true`). Its tracking is described in :ref:`Elements <sec.dynmap.elements>` and compared with lines of thin elements in :ref:`Lines of thin elements <sec.dynmap.thinlines>` of the chapter :doc:`Dynamic Maps <mad_phy_dynmap>`. It defines the following attributes. With a zero length, it is tracked as a thin kick of its integrated strengths :literal:`knl` and :literal:`ksl`, identical to a :var:`multipole` and as the other straight magnets, while its strengths :literal:`k0`, :literal:`k1`, :literal:`k2` and their skew counterparts are ignored with a warning:

**k0**
	 A *number* specifying the normal dipolar strength of the element [m\ :math:`^{-1}`]. The default is the field that bends the reference particle of charge one along the arc, as for the bending magnets, and an explicit :const:`0` gives a bent reference without dipole field. The multipoles from the :var:`sextupole` have no default :literal:`k0`: with an :literal:`angle`, their dipole field must be given, e.g. by :literal:`knl`. (default: :literal:`angle/l`, i.e. :const:`0` without :literal:`angle` or length).

**k0s**
	 A *number* specifying the skew dipolar strength of the element [m\ :math:`^{-1}`]. (default: :const:`0`).

**k1, k1s**
	 A *number* specifying respectively the normal and skew quadrupolar strengths of the element [m\ :math:`^{-2}`]. (default: :const:`0`).

**k2, k2s**
	 A *number* specifying respectively the normal and skew sextupolar strengths of the element [m\ :math:`^{-3}`]. (default: :const:`0`).

**fastmap**
	 A *logical* selecting the body of a quadrupole with an :literal:`angle` and a curved field (:literal:`straight_field=false`) for the particles and the damaps of order 1 and 2: :const:`nil` chooses the fast map if it is faster and at least as accurate as the body of the :var:`sbend`, :const:`true` asks for the fast map and :const:`false` for the :var:`sbend`, see :ref:`Curved quadrupole <sec.dynmap.quadh>`. (default: :const:`nil`).


Sextupole
"""""""""

The :var:`sextupole` element is a straight element and defines the following attributes:

**k2, k2s**
	 A *number* specifying respectively the normal and skew sextupolar strengths of the element [m\ :math:`^{-3}`]. (default: :const:`0`).


Octupole
""""""""

The :var:`octupole` element is a straight element and defines the following attributes:

**k3, k3s**
	 A *number* specifying respectively the normal and skew octupolar strengths of the element [m\ :math:`^{-4}`]. (default: :const:`0`).


Decapole
""""""""

The :var:`decapole` element is a straight element and defines the following attributes:

**k4, k4s**
	 A *number* specifying respectively the normal and skew decapolar strengths of the element [m\ :math:`^{-5}`]. (default: :const:`0`).


Dodecapole
""""""""""

The :var:`dodecapole` element is a straight element and defines the following attributes:

**k5, k5s**
	 A *number* specifying respectively the normal and skew dodecapolar strengths of the element [m\ :math:`^{-6}`]. (default: :const:`0`).


Solenoid
""""""""

The :var:`solenoid` element defines the following attributes:

**ks, ksi**
	 A *number* specifying respectively the strength [rad/m] and the integrated strength [rad] of the element. A positive value points toward positive :math:`s`. (default: :const:`0`).

**sol_fringe**
	 A *logical* enabling the paraxial soft-edge fringe fields of T. Gorlov [#gorlov]_ (eqs 28, 29) at both ends of the body. They are also enabled when one of the coefficients :literal:`m1`, :literal:`m2`, :literal:`p0`, :literal:`s0` is not zero, otherwise the fringe fields are hard-edge, i.e. identity in canonical coordinates. The transverse map is exact inverse backward and symplectic, the time :math:`t` is not changed. The length of the element is the effective length :math:`L = \int b(z)dz`. (default: :const:`false`).

**m1, m2, p0, s0**
	 A *number* specifying the soft-edge coefficients of the normalized field profile :math:`b(z)` used by :literal:`sol_fringe` [m, m\ :math:`^2`, m\ :math:`^{-1}`, m\ :math:`^{-3}`], e.g. :math:`m_1 = R(\frac{1}{2}-\frac{3\pi}{32})`, :math:`m_2 = R^2(\frac{3}{4}-\frac{3\pi}{16})`, :math:`p_0 = \frac{45\pi}{256R}`, :math:`s_0 = \frac{1575\pi}{2048R^3}` for a current loop of radius :math:`R` and :math:`L=2R`. With :literal:`sol_fringe` enabled, zero coefficients give the hard-edge limit of the linear map with the leading order nonlinear terms (eq. 26). (default: :const:`0`).


Multipole
"""""""""

The :var:`multipole` element is a thin element, tracked as a marker when it has no strength, i.e. :literal:`knl`, :literal:`ksl`, :literal:`dknl`, :literal:`dksl`, :literal:`ksi` and :literal:`angle` are all zero, and defines the following attributes: 

**knl, ksl**
	 A *list* specifying respectively the normal and skew multipolar integrated strengths of the element [m\ :math:`^{-i+1}`]. (default: :literal:`{}`).

**dknl, dksl**
	 A *list* specifying respectively the normal and skew errors of the multipolar integrated strengths of the element [m\ :math:`^{-i+1}`]. (default: :literal:`{}`).

**ksi**
	 A *number* specifying the integrated strength of a thin solenoid [rad]. (default: :const:`0`).

With a non-zero :var:`angle`, the tracking of a :var:`multipole` rotates the frame by :var:`angle` exactly as the survey, in two half rotations around the kick of all its multipoles (:literal:`knl` and :literal:`ksl`). With :literal:`knl[1]` equal to :var:`angle`, the reference particle follows the orbit of the survey up to a residual angle of order :math:`\text{angle}^3/24`, a kick not being a rotation, and a non-zero :var:`lrad` adds the field curvature term :math:`-\text{knl}[1]^2 x/\text{lrad}` to :math:`p_x`. :literal:`ksl[1]` is a plain kick of the reference particle, with or without :var:`angle`.


TKicker
"""""""

The :var:`tkicker` element is the *root object* of kickers and defines or overrides the following attributes:

**hkick**
	 A *number* specifying the horizontal kick of the element [rad]. By convention, a positive horizontal kick increases :math:`p_x` of a positive charge, i.e. :var:`hkick` :math:`\equiv` :expr:`- knl[1]`, while :literal:`vkick` :math:`\equiv` :expr:`ksl[1]` increases :math:`p_y`. The kicks are fields multiplied by the charge of the particle, e.g. :expr:`hkick=1e-4` gives :math:`\Delta p_x = 10^{-4}` for a proton and :math:`-10^{-4}` for an electron, for the :var:`hkicker`, :var:`kicker` and :var:`tkicker`, thin or thick. (default: :const:`0`).

**vkick**
	 A *number* specifying the vertical kick of the element [rad]. By convention, a positive vertical kick increases :math:`p_y`, i.e. :var:`vkick` :math:`\equiv` :expr:`ksl[1]`. (default: :const:`0`).


Kicker, HKicker, VKicker
""""""""""""""""""""""""

The :var:`kicker` element inheriting from the :var:`tkicker` element, is the *root object* of kickers involved in the orbit correction and defines the following attributes:

**chkck, cvkck**
	 A *number* specifying respectively the horizontal and vertical correction kicks of the element set by the :doc:`correct <mad_cmd_correct>` command [rad], added to :literal:`hkick` and :literal:`vkick` by the tracking. (default: :const:`0`).


The :var:`hkicker` (horizontal kicker) and :var:`vkicker` (vertical kicker) elements define the following attribute:

**kick**
	 A *number* specifying the kick of the element in its main direction [rad], i.e. :literal:`hkick` of the :var:`hkicker` and :literal:`vkick` of the :var:`vkicker` are deferred to :literal:`kick`. (default: :const:`0`).


Monitor, HMonitor, VMonitor
"""""""""""""""""""""""""""

The :var:`monitor` element is the root object of monitors involved in the orbit correction, tracked as a drift, and defines the following attribute:

**merr**
	 A *mappable* specifying the reading errors of the monitor with the following fields, used by the :doc:`correct <mad_cmd_correct>` command with :literal:`monerr` and set by the :doc:`errors <mad_cmd_errors>` command with :literal:`mrerr`. (default: :const:`false`).

**mredx, mredy**
	 A *number* specifying respectively the readout :math:`x`\ , :math:`y`\ -offset error of the element [m]. The offset is added to the beam position during orbit correction (after scaling). (default: :const:`0`).

**mresx, mresy**
	 A *number* specifying respectively the readout :math:`x`\ , :math:`y`\ -scaling error of the element. The scale factor multiplies the beam position by :expr:`1+mres` (before offset) during orbit correction. [#f7]_ (default: :const:`0`).


The :var:`hmonitor` (horizontal monitor) and :var:`vmonitor` (vertical monitor) elements are specialisations inheriting from the :var:`monitor` element.

RFCavity
""""""""

The :var:`rfcavity` element defines the following attributes:

**volt**
	 A *number* specifying the peak RF voltage of the element [MV]. (default: :const:`0`).

**freq**
	 A *number* specifying a non-zero RF frequency of the element [MHz]. (default: :const:`0`).

**lag**
	 A *number* specifying the RF phase lag of the element in unit of :math:`2\pi`. (default: :const:`0`).

**harmon**
	 A *number* specifying the harmonic number of the element if :var:`freq` is zero. (default: :const:`0`).

**n_bessel**
	 A *number* specifying the transverse focussing effects order of the element. (default: :const:`0`).

**no_cavity_totalpath**
	 A *logical* specifying the time used inside the body of the element. By default, the body uses the total path, with the RF phase :literal:`lag` referred to the time of the reference particle at the center of the element, and :const:`true` uses the time of the tracking instead. (default: :const:`false`).

**pnl, psl**
	 A *list* specifying the RF phases of the normal and skew multipolar strengths order by order in unit of :math:`2\pi`, the missing orders being :const:`0`. As soon as one of them is given, the order :math:`n` has its own phase :math:`2\pi\,\text{pnl}[n] - \omega t` with the sign of the static multipole at the phase :const:`0`, and :literal:`lag` acts on the voltage only. (default: :const:`false`, i.e. the phase of the voltage plus half a turn for all the orders, as PTC).

**knorm**
	 A *logical* specifying that :literal:`knl` and :literal:`ksl` are normalized strengths as in MAD-X, multiplied by :math:`P_0c` of the beam at the tracking, used by the :literal:`rfmultipole` of the :literal:`MADX` environment. (default: :const:`false`).

The frequency is :math:`f = \text{harmon}\, c\beta/L` when :literal:`freq` is zero, with :math:`L` the length of the sequence, and a non-zero voltage with a non-positive frequency raises an error. The multipolar strengths :literal:`knl` and :literal:`ksl` of the element, if any, are modulated by the RF phase, see :var:`rfmultipole`.


RFMultipole
"""""""""""

The :var:`rfmultipole` element is the :var:`rfcavity` element with another name: the RF elements of MAD-NG are one element, the cavity of PTC (fpp_book, routine :literal:`KICKCAVR`), whose multipolar strengths :literal:`knl` and :literal:`ksl` (plus :literal:`dknl` and :literal:`dksl`) are physical strengths, i.e. integrated voltages divided by :math:`10^3` [GV m\ :math:`^{-n+1}`], divided by the reference momentum :math:`P_0c` [GeV] in the map. The transverse kick is

.. math::

   p_x + ip_y \leftarrow p_x + ip_y - \frac{q}{P_0c}\sum_n (\text{knl}_n\cos\varphi_n - i\,\text{ksl}_n\cos\psi_n)\,(x+iy)^{n-1}/(n-1)!,

with :math:`\varphi_n = 2\pi\,\text{pnl}[n] - \omega t` and :math:`\psi_n = 2\pi\,\text{psl}[n] - \omega t`, i.e. the kick of the static :var:`multipole` for the phases :const:`0`, and by default :literal:`pnl` = :literal:`psl` = :literal:`lag` + 1/2 for all the orders, i.e. the opposite sign of the static multipole for :math:`\cos(2\pi\,\text{lag}-\omega t) = 1`, as PTC. The longitudinal kick, proportional to the sines, derives from the same potential (Panofsky-Wenzel theorem, symplectic to the rounding). Inside a thick element the phases follow the shift of the phase of the voltage by the transit time. These rules were checked for a proton of 450 GeV at 400 MHz: by default the element equals the :literal:`ptc_track` of MAD-X 5.09.01 to all the printed digits (e.g. :literal:`knl={0, 1e-3}` at :math:`x=10^{-3}`: :math:`\Delta p_x = 2.222227053\cdot 10^{-9}` at :math:`t=0`, :math:`1.486002105\cdot 10^{-9}` and :math:`\Delta p_t = -6.925923786\cdot 10^{-12}` at :math:`t=0.1` m), the :var:`rfcavity` with the same attributes gives the same particle bit for bit, a phase :literal:`pnl` gives the kick :math:`-\text{knl}_2\,x\cos(2\pi\,\text{pnl}[2]-\omega t)/P_0c` to all the digits, and :expr:`rfmultipole{knl={0, pc*k}, pnl={}}` at :math:`t=0` equals :expr:`multipole{knl={0, k}}` to the rounding. With :expr:`knorm=true`, phases :literal:`pnl`, :literal:`psl` per order and normal and skew strengths of orders 1 to 3, the element equals the :literal:`track` of MAD-X 5.09.01 to the 10 printed digits on the six coordinates, see :doc:`Differences <mad_phy_differences>`.

The :var:`crabcavity` element is the same RF element with the dipolar strength :literal:`knl[1]` given by its voltage :literal:`volt` [MV], no accelerating voltage, and the phase shifted by :math:`-\pi/2`, i.e. :expr:`crabcavity{volt=V, lag=a}` is :expr:`rfmultipole{knl={V*1e-3}, pnl={a+1/4}}` (to :math:`10^{-21}`), and with :expr:`lag=0` the kick

.. math::

   p_x \leftarrow p_x - \frac{qV}{P_0c}\sin(\omega t)

that vanishes for the reference particle, and the energy kick

.. math::

   p_t \leftarrow p_t - \frac{qV}{P_0c}\,\omega x\cos(\omega t)

required by the Panofsky-Wenzel theorem, e.g. for protons of 450 GeV, 3 MV at 400 MHz, the kick equals this formula to 12 digits at :math:`t = 0.01`, :math:`0.05` and :math:`0.2` m, and :math:`\partial p_x/\partial t = \partial p_t/\partial x = -\frac{qV}{P_0c}\omega` (symplectic to :math:`2\cdot 10^{-20}`).


ElSeparator
"""""""""""

The :var:`elseparator` element defines the following attributes:

**ex, ey**
	 A *number* specifying respectively the electric field :math:`x`\ , :math:`y`\ -strength of the element [MV/m]. (default: :const:`0`).

**exl, eyl**
	 A *number* specifying respectively the integrated electric field :math:`x`\ , :math:`y`\ -strength of the element [MV]. (default: :const:`0`).

The electric field :math:`(E_x, E_y)` pushes a positive charge along :math:`(x, y)` and is not sensitive to the element direction. With a zero length, :var:`exl` and :var:`eyl` define a thin electrostatic kick, the limit of the thick element at first order in the field. The fields, the integrated fields and the length can be knobs (parameters of the tracked damaps), also with a zero nominal field, which keep the map of the separator and are tracked by the compiled maps.


Wiggler
"""""""

The :var:`wiggler` element is a single body of length :literal:`l` made of :literal:`npole` poles of length :literal:`l/npole` with an alternating dipolar field of hard edges, tracked as straight drifts and straight dipolar kicks (model :literal:`'DKD'`) with the dipole fringe field of PTC (:literal:`FRINGE_DIPOLE`) applied at each step of the field, i.e. at the entry, at the exit and between two poles, as one map of the step of strength. It acts in the plane normal to the field (a :literal:`vkick` acts as an :literal:`hkick` in the rotated plane) and gives the vertical focusing of the hard edges

.. math::

   M_{43} = -\int k_0^2\,ds, \qquad k_0 = w_j\,\text{hkick}\,\text{npole}/l \text{ in the pole } j,

with :math:`w_j` the weights of :literal:`wpole`, e.g. :math:`M_{43} = -2.8999\cdot 10^{-4}` m\ :sup:`-1` instead of :math:`-2.9\cdot 10^{-4}` for electrons of 3 GeV, :math:`l=1`, :literal:`npole=10` and :literal:`hkick=2e-3`, equal to a chain of 10 straight :var:`rbend` of the same angles to :math:`2\cdot 10^{-16}` in relative (and :math:`M_{33}` to 12 digits), symplectic to :math:`3\cdot 10^{-16}`. Its default :literal:`fringe` is :literal:`fringe.bend`, :expr:`fringe=0` removes the faces (no vertical focusing), :literal:`hgap` and :literal:`fint` (:literal:`fintx` at the exit) give the finite width of all the edges and reduce the focusing (:math:`-2.674\cdot 10^{-4}` for :math:`4\,\text{hgap}\cdot\text{fint} = 4` mm), and :literal:`kill_ent_fringe`, :literal:`kill_exi_fringe` act on the entry and exit faces only, which do not focus when the orbit is parallel to the axis there. The body is integrated at the order of the method, raised to :const:`6` when the kick of a pole per slice exceeds 1 mrad, which gives the lengthening of the path :math:`\int p_x^2/2\,ds` (:math:`1.33333\cdot 10^{-7}` m in the example above, against :math:`3.75\cdot 10^{-7}` m with the order 2 and 1 slice per pole). The field is the hard-edge model of MAD-NG, not the wiggler model of D. Sagan of PTC (fpp_book, :literal:`Sg_sagan_wiggler.f90`). It defines the following attributes:

**hkick, vkick**
	 A *number* specifying respectively the horizontal and vertical kicks of a full pole [rad]. The sign alternates from pole to pole. (default: :const:`0`).

**npole**
	 A *number* specifying the number of poles. (default: :const:`10`).

**wpole**
	 A *list* specifying the relative strengths of the first poles at both ends of the body (ramps), the other poles have the full strength. (default: :expr:`{0.25, 0.75}`).

**knl, ksl**
	 A *list* specifying the normal and skew integrated multipolar strengths of a pole, the same in all the poles (only the dipolar field has the ramps and the alternating sign). (default: :const:`{}`).

**model, method, nslice**
	 The integration model, method and number of slices of each pole. (default: :literal:`'DKD'`, :const:`false`, i.e. :literal:`cmd.method`, :const:`1`).

BeamBeam
""""""""

The :var:`beambeam` element is a thin element giving the kick of a Gaussian bunch of the opposite beam, repulsive for charges of the same sign. The velocity factor of the force, :math:`(1+\beta\beta_b)/(\beta+\beta_b)` for a bunch moving in the opposite direction (:literal:`bbdir=-1`) and :math:`(1-\beta\beta_b)/\beta` in the same direction (:literal:`bbdir=1`, where the electric and magnetic forces nearly cancel), as in MAD-X, is evaluated at the reference :math:`\beta` of the tracked beam, i.e. the kick does not depend on :math:`p_t` (4D kick, symplectic in 6D). It is tracked only if :literal:`enabled` is :const:`true` (it is a marker otherwise), and defines the following attributes:

**enabled**
	 A *logical* enabling the kick of the element. (default: :const:`false`).

**sigx, sigy**
	 A *number* specifying the rms sizes of the opposite bunch [m]. (default: :const:`1e-10`).

**sigtol**
	 A *number* specifying the relative tolerance below which the opposite bunch is considered round. (default: :const:`1e-12`).

**xma, yma**
	 A *number* specifying the transverse position of the opposite bunch [m]. (default: :const:`0`).

**dpx, dpy**
	 A *number* specifying the kicks subtracted to the beam-beam kick [rad], e.g. to compensate the orbit kick. (default: :const:`0`).

**npart**
	 A *number* specifying the number of particles of the opposite bunch, overridden by :literal:`bbeam`. (default: :const:`1`).

**charge**
	 A *number* specifying the charge of the particles of the opposite bunch, overridden by :literal:`bbeam`. (default: :const:`1`).

**bbdir**
	 A *number* specifying the direction of the bunch that gives the kick, :const:`-1` for the opposite direction (head-on collisions) and :const:`1` for the same direction. (default: :const:`-1`).

**bbeam**
	 A *beam* of the opposite bunch, giving its :literal:`npart`, :literal:`charge` and velocity. (default: :const:`false`).

**bb6D**
	 A *logical* selecting the 6D (synchro-beam) kick, not yet implemented. (default: :const:`false`).

**kckorbit**
	 A *logical* enabling the orbit kick, i.e. the kick of the particles and the constant part of the kick of the damaps. Without it, the element changes only the optics of the damaps (e.g. the beam-beam tune shift). The global option :literal:`MAD.option.kckorbit` has the same effect for all the elements. (default: :const:`false`).

Wire
""""

The :var:`wire` element gives the kick of a current carrying wire parallel to the beam, and defines the following attributes:

**current**
	 A *number* specifying the current of the wire [A]. (default: :const:`0`).

**xma, yma**
	 A *number* specifying the transverse position of the wire [m]. (default: :const:`0`).

**l_phy, l_int**
	 A *number* specifying respectively the physical length of the wire and its integration length [m]. (default: :const:`0`).

**dpx, dpy**
	 A *number* specifying the kicks subtracted to the wire kick [rad]. (default: :const:`0`).

**kckorbit**
	 A *logical* enabling the orbit kick as for the :var:`beambeam` element. (default: :const:`nil`).

**model, method, nslice**
	 The integration model, method and number of slices of the element. (default: :literal:`'DKD'`, :const:`false`, i.e. :literal:`cmd.method`, :const:`1`).

ACKicker
""""""""

The :var:`ackicker` element is an AC dipole driving the beam at the tune :literal:`drv_q`, the elements :var:`hackicker` and :var:`vackicker` select the horizontal (:literal:`plane='x'`) and vertical (:literal:`plane='y'`) planes, the :var:`ackicker` itself has no plane and cannot be tracked. It defines the following attributes:

**volt, freq, lag**
	 A *number* specifying respectively the amplitude, the frequency in unit of the revolution frequency and the phase in unit of :math:`2\pi` of the kick :math:`\Delta p = 0.3\,r\,\text{volt}\,\sin(2\pi(n\,\text{freq}+\text{lag}))/P_0c` at turn :math:`n`, where :math:`r` is the factor of the :literal:`ramp` and the sign follows the charge and the element direction. (default: :const:`0`).

**ramp**
	 A *list* of four turn numbers :literal:`{t1, t2, t3, t4}` specifying the ramp of the amplitude: :const:`0` before :literal:`t1`, linear up to :literal:`t2`, flat up to :literal:`t3`, linear down to :literal:`t4`, and :const:`0` after. (default: :expr:`{0,0,0,0}`).

**nat_q, drv_q**
	 A *number* specifying respectively the natural tune of the plane and the driving tune. (default: :const:`0`).

**ac_bet**
	 A *number* specifying the beta function at the element to model the AC dipole by its equivalent quadrupole of gradient :math:`2(\cos 2\pi Q_d - \cos 2\pi Q)/(\beta \sin 2\pi Q)` (adiabatic driving), instead of the time dependent kick. (default: :const:`false`).

**model, method, nslice**
	 The integration model, method and number of slices of the element. (default: :literal:`'DKD'`, :const:`false`, i.e. :literal:`cmd.method`, :const:`1`).

NLLens
""""""

The :var:`nllens` element is the thin non-linear lens of IOTA, tracked only if :literal:`enabled` is :const:`true` (it is a marker otherwise), and defines the following attributes:

**knll, cnll**
	 A *number* specifying respectively the integrated strength and the dimensional parameter of the lens. (default: :const:`0`).

**enabled**
	 A *logical* enabling the kick of the element. (default: :const:`false`).

LinMap
""""""

The :var:`linmap` element is the thin uncoupled linear map of the transverse planes between two sets of optical functions (without dispersion, inverted when tracking backward), and defines the following attributes:

**bet0, bet1**
	 A *beta0* block (or a *mappable* with :literal:`beta11`, :literal:`alfa11`, :literal:`mu1`, :literal:`beta22`, :literal:`alfa22`, :literal:`mu2`) specifying the optical functions at the entry and the exit of the element, missing values are taken from the other block (default :literal:`beta=1`, :literal:`alfa=0`, :literal:`mu=0`). (default: :const:`nil`).

**update**
	 A *callable* :literal:`(elm, mflw, lw, istp)` invoked before the map to update the element. (default: :const:`false`).

**nslice**
	 A *number* specifying the number of slices. (default: :const:`1`).

GenMap
""""""

The :var:`genmap` element defines the following attributes: [#f8]_

**damap**
	 A :var:`damap` applied once to the tracked objects (thin lens).

**update**
	 A *callable* :literal:`(elm, mflw, lw, istp)` invoked once before the map is applied, to update the :var:`damap`. (default: :const:`false`)

**nslice**
	 A *number* specifying the number of slices, without effect on the map (thin lens). (default: :const:`1`).

The :var:`damap` is composed with the tracked damaps, which must have the same GTPSA descriptor (an error is raised otherwise), and evaluated at the coordinates of the tracked particles. A map that depends on the tracked objects or on the beam is therefore built by :literal:`update` from the map flow, see the thin dipole in the Examples section.

The :var:`genmap` is a thin lens that generalizes the :literal:`matrix` element of MAD-X and behaves as a multipole: the :var:`damap` is applied once whatever the method and :literal:`nslice`, between the two half kicks of its thin multipoles :literal:`knl` and :literal:`ksl` (radiating with :literal:`lrad` as a multipole), without curvature nor fringe fields. Its length :literal:`l` and its :literal:`angle` only set the geometry, i.e. the positions, the survey and the length of the misalignment, so a non-zero :literal:`angle` rotates the frame of the survey and the :var:`damap` must include this change of frame. Backward (:literal:`sdir=-1`), the half kicks and the map are inverted, the map being exact to the order of the :var:`damap`. A static :var:`damap` is an expansion around zero: composed with a damap whose orbit is far from zero, its high order coefficients are those of the truncated expansion, which :literal:`update` can rebuild.


SLink
"""""

The :var:`slink` element defines the following attributes: [#f9]_

**sequence**
	 A *sequence* to switch to right after exiting the element. (default: :const:`nil`)

**range**
	 A *range* specifying the span over the sequence to switch to, as expected by the sequence method :func:`:siter`. (default: :const:`nil`).

**nturn**
	 A *number* specifying the number of turn to track the sequence to switch to, as expected by the sequence method :func:`:siter`. (default: :const:`nil`).

**dir**
	 A *number* specifying the :math:`s`-direction of the tracking of the sequence to switch to, as expected by the sequence method :func:`:siter`. (default: :const:`nil`).

**update**
	 A *callable* :literal:`(elm, mflw)` invoked before retrieving the other attributes when entering the element. (default: :const:`false`)


Assembly
""""""""

The :var:`assembly` element groups the elements of its *list* part (or of the *list* named by the sequence) to misalign them together as a rigid body with its attribute :literal:`misalign`. It requires a positive length :literal:`l`, and is inserted in the sequence before and after its content, the elements keeping their positions in the sequence, see :ref:`Assemblies <sec.phy.align.asm>` in the chapter :doc:`Misalignments <mad_phy_alignments>`.

Translate
"""""""""

The :var:`translate` element is a patch element and defines the following attributes:

**dx, dy, dz**
	 A *number* specifying respectively :math:`x`\ , :math:`y`\ , :math:`z`-translation (along the :math:`s`-axis) of the reference frame [m]. (default: :const:`0`)


XRotation, YRotation, SRotation
"""""""""""""""""""""""""""""""

The :var:`xrotation` (rotation around :math:`x`-axis), :var:`yrotation` (rotation around :math:`y`-axis) and :var:`srotation` (rotation around :math:`s`-axis) elements are patches element and define the following attribute:

**angle**
	 A *number* specifying the rotation angle around the axis of the element [rad]. (default: :const:`0`).


ChangeRef
"""""""""

The :var:`changeref` element is a patch element and defines the following attributes:

**dx, dy, dz**
	 A *number* specifying respectively :math:`x`\ , :math:`y`\ , :math:`z`-translation (along the :math:`s`-axis) of the reference frame [m]. (default: :const:`0`)

**dtheta, dphi, dpsi**
	 A *number* specifying respectively :math:`y`\ , :math:`-x`\ , :math:`s`-rotation of the reference frame applied in this order after any translation [rad]. (default: :const:`0`)


ChangeDir
"""""""""

The :var:`changedir` element is a patch element that reverses the direction of the sequence during the tracking.

ChangeNrj
"""""""""

The :var:`changenrj` element is a patch element and defines the following attributes:

**dnrj**
	 A *number* specifying the change by :math:`\delta_E` of the *reference* beam energy [GeV], per unit charge for a beam created with the option :var:`nocharge`. The momenta of the particles or damaps belonging to the reference beam (i.e. not owning a beam) are updated, while other particles or damaps owning their beam are ignored. (default: :const:`0`)

.. _sec.elm.flgs:

Flags
-----

The :var:`element` module exposes the following *object* flags through :literal:`MAD.element.flags` to use in conjunction with the methods :literal:`select` and :literal:`deselect`: [#f10]_ 

**none**
	 All bits zero.

**selected**
	 Set if the element has been selected.

**disabled**
	 Set if the element has been disabled, e.g. for orbit correction.

**observed**
	 Set if the element has been selected for observation, e.g. for output to TFS table.
	 The :literal:`$end` markers are selected for observation by default, and commands with the :literal:`observe` attribute set to :const:`0` discard this flag and consider all elements as selected for observation.

**implicit**
	 Set if the element is implicit, like the temporary *implicit* drifts created on-the-fly by the :var:`sequence` :math:`s`-iterator. This flag is used by commands with the :literal:`implicit` attribute.

**rbarclen**
	 Set if the length of the element has been converted from the chord to the arc length (option :literal:`rbarc` of the MADX environment), to avoid a second conversion.

**layangle**
	 Set if the element :var:`angle` must be used by layout plot. This flag is useful to plot multiple sequence layouts around interaction points, like :literal:`lhcb1` and :literal:`lhcb2` around :literal:`IP1` and :literal:`IP5`.

.. _sec.elm.frng:

Fringe fields
-------------

The :var:`element` module exposes the following flags through :literal:`MAD.element.flags.fringe` to *control* the elements fringe fields through their attribute :literal:`fringe`, or to *restrict* the activated fringe fields with the commands attribute :literal:`fringe`: [#f11]_ 

**none**
	 All bits zero.

**bend**
	 Control the element fringe fields for bending fields.

**mult**
	 Control the element fringe fields for multipolar fields up to :literal:`frngmax` order.

**rfcav**
	 Control the element fringe fields for rfcavity fields.

**solen**
	 Control the element fringe fields for solenoid fields.

**qsad**
	 Control the element fringe fields for multipolar fields with extra terms for quadrupolar fields for compatibility with SAD.

**comb**
	 Control the element fringe fields for combined bending and multipolar fields.

**combqs**
	 Control the element fringe fields for combined bending and multipolar fields with extra terms for quadrupolar fields for compatibility with SAD.

The default value of the attribute :literal:`fringe` is :literal:`bend` for :var:`sbend`, :var:`rbend` and :var:`wiggler`, :literal:`solen` for :var:`solenoid`, and :const:`0` for the other thick elements.

The *element* :var:`thick_element` provides a dozen of attributes to parametrize the aforementioned fringe fields. Note that in some future, part of these attributes may be grouped into a *mappable* to ensure a better consistency of their parametrization.

.. _sec.elm.subelm:

Sub-elements
------------

An element can have thin or thick sub-elements stored in its *list* part, hence the length operator :literal:`#` returns the number of them. The attribute :literal:`sat` of sub-elements, i.e. read :literal:`s`\ ub-\ :literal:`at`\ , is interpreted as their relative position from the entry of their enclosing main element, that is a fractional of its length. The positions of the sub-elements can be made absolute by dividing their :literal:`sat` attribute by the length of their main element using lambda expressions. The sub-elements are only considered and valid in the :literal:`drift_element` and :literal:`thick_element` kinds that implement the methods :literal:`:index_sat`, :literal:`:insert_sat`, :literal:`:remove_sat`, and :literal:`:replace_sat` to manage sub-elements from their :literal:`sat` attribute. The sequence method :literal:`:install` updates the :literal:`sat` attribute of the elements installed as sub-elements if the *logical* :literal:`elements.subelem` of the packed form is enabled, i.e. when the :math:`s`-position determined by the :literal:`at`, :literal:`from` and :literal:`refpos` attributes falls inside a non-zero length element already installed in the sequence that is not an *implicit* drift. The physics of thick sub-elements will shield the physics of their enclosing main element along their length, unless they combine their attributes with those of their main element using lambda expressions to select some combined function physics. Each sub-element must fit entirely in its main element, and the declaration order must follow the physical traversal: backward positions and overlapping intervals raise an error, while consecutive thin sub-elements may share the same position. Nested sub-elements are not supported. These bounds are checked when a sequence is built or updated, and before tracking or surveying a main element with sub-elements, including after attribute or knob changes.

.. _sec.elm.aper:

Aperture
--------

All the apertures are *mappable* defined by the following attributes in the tilted frame of an element, see the chapter :doc:`Aperture <mad_phy_aperture>` for the checks during the tracking:

**kind**
	 A *string* specifying the aperture shape. (no default).

**tilt**
	 A *number* specifying the tilt angle of the aperture [rad]. (default: :const:`0`).

**xoff, yoff**
	 A *number* specifying the transverse :math:`x,y`\ -offset of the aperture centre [m] in the frame of the element. (default: :const:`0`).

The aperture shape is rotated by :literal:`tilt` around its centre placed at the offsets, i.e. the particle position :math:`(x,y)` in the tilted frame of the element is first shifted by the offsets, then rotated by :literal:`-tilt`, before the check against the shape:

.. math::

   x_a &= (x-\text{xoff})\cos(\text{tilt}) + (y-\text{yoff})\sin(\text{tilt}), \\
   y_a &= (y-\text{yoff})\cos(\text{tilt}) - (x-\text{xoff})\sin(\text{tilt}).

When :literal:`tilt`, :literal:`xoff` or :literal:`yoff` are not set, the MAD-X element attributes :literal:`aper_tilt` and :literal:`aper_offset` (with the same signs) are used instead. These quantities do not depend on the directions :literal:`edir` and :literal:`sdir`.

**maper**
	 A *mappable* specifying a smaller aperture [#f12]_ than the :literal:`polygon` aperture to use before checking the polygon itself to speed up the test. The attributes :literal:`tilt`, :literal:`xoff` and :literal:`yoff` are ignored and superseded by the ones of the :literal:`polygon` aperture. (default: :const:`nil`).


The supported aperture shapes are listed hereafter. The parameters defining the shapes are expected to be in the *list* part of the apertures and defines the top-right sector shape, except for the :literal:`polygon`:

**square**
	 A square shape with one parameter defining the side half-length.

**rectangle**
	 A rectangular shape with two parameters defining the :math:`x`\ , :math:`y`\ -half lengths.

**circle**
	 A circular shape with one parameter defining the radius.

**ellipse**
	 An elliptical shape with two parameters defining the :math:`x`\ , :math:`y`\ -radii.

**rectcircle**
	 A rectangular shape intersected with a circular shape with three parameters defining the :math:`x`\ , :math:`y`\ -half lengths and the radius.

**rectellipse**
	 A rectangular shape intersected with an elliptical shape with four parameters defining the :math:`x`\ , :math:`y`\ -half lengths and the :math:`x`\ , :math:`y`\ -radii.

**racetrack**
	 A rectangular shape with corners rounded by an elliptical shape with four parameters defining the :math:`x`\ , :math:`y`\ -half lengths and the corners :math:`x`\ , :math:`y`\ -radii.

**octagon**
	 A rectangular shape with corners truncated by a triangular shape with four parameters defining the :math:`x`\ , :math:`y`\ -half lengths and the triangle :math:`x`\ , :math:`y`\ -side lengths. An octagon can model hexagon or diamond shapes by equating the triangle lengths to the rectangle half-lengths.

**polygon**
	 A polygonal shape defined by two vectors :var:`vx` and :var:`vy` holding the vertices coordinates. The polygon does not need to be convex, simple or closed, but in the latter case it will be closed automatically by joining the first and the last vertices. A position is inside when its winding number is not zero, e.g. the centre of a pentagram is inside, as is every point of its five branches.

**bbox**
	 A 4D bounding box with four parameters defining the upper limits of the absolute values of :math:`x`, :math:`p_x`, :math:`y` and :math:`p_y`.


All the parameters are in [m]. As in MAD-X, the extents of the shapes :literal:`square`, :literal:`rectangle`, :literal:`ellipse`, :literal:`rectcircle`, :literal:`rectellipse`, :literal:`racetrack` and :literal:`octagon` that are zero or missing do not limit the aperture. An aperture without :literal:`kind` is a :literal:`circle`, and a circle of radius zero means an undefined aperture, i.e. the default aperture of the command is used instead (see the attribute :literal:`aperture` of :doc:`track <mad_cmd_track>`).

The following example defines three classes of quadrupoles with different apertures, i.e. a racetrack rotated by :math:`\pi/2` and shifted, a diamond (octagon with the triangle lengths equal to the half-lengths), and a hexagon (polygon) with an inner circular aperture to speed up the test, and tracks four particles through them:

.. code-block:: mad

	local sequence, beam, track, vector in MAD
	local quadrupole in MAD.element
	local pi, cos, sin in math
	local mq = quadrupole 'mq' { l=1,                               -- new class
	  aperture = { kind='racetrack',
	               tilt=pi/2, xoff=1e-3, yoff=5e-4,                 -- attributes
	               0.06,0.04,0.01,0.01 }                            -- parameters
	}
	local mqdiam = quadrupole 'mqdiam' { l=1,                       -- new class
	  aperture = { kind='octagon', xoff=1e-3, yoff=1e-3,            -- attributes
	               0.06,0.04,0.06,0.04 }                            -- diamond
	}
	local vx = vector(6):seq():map \i -> 0.05*cos((i-1)*pi/3)       -- hexagon
	local vy = vector(6):seq():map \i -> 0.05*sin((i-1)*pi/3)
	local mqpoly = quadrupole 'mqpoly' { l=1,                       -- new class
	  aperture = { kind='polygon', vx=vx, vy=vy,                    -- parameters
	               maper={kind='circle', 0.04} }                    -- inner aperture
	}
	local seq = sequence 'line' { l=6, refer='entry',
	  mq 'q1' { at=0 }, mqdiam 'q2' { at=2 }, mqpoly 'q3' { at=4 } }
	seq.beam = beam { particle='proton', energy=450 }
	local X0 = { {x=0.045}, {y=0.045}, {x=0.02, y=0.02}, {x=0.03, y=0.03} }
	local tbl, mflw = track { sequence=seq, X0=X0 }
	print(tbl.lost, mflw.npar, mflw[1].id)                          -- 3 1 3

The particle 1 is lost in :literal:`q1`, whose racetrack rotated by :math:`\pi/2` has a horizontal half-length of 0.04 m, the particles 2 and 4 are lost in the diamond of :literal:`q2` (:math:`|x|/0.06+|y|/0.04 > 1`), and only the particle 3 reaches the end of the line.

.. _sec.elm.misalign:

Misalignment
------------

The misalignments are *mappable* defined at the entry of an element by the following attributes, see the chapters :doc:`Geometric Maps <mad_phy_geomap>` and :doc:`Dynamic Maps <mad_phy_dynmap>` for their maps:

**dx, dy, dz**
	A *number* specifying the :math:`x`\ , :math:`y`\ , :math:`z`\ -displacement (along the :math:`s`-axis) at the element entry [m], see :numref:`fig-gen-dispxs` and :numref:`fig-gen-dispys`. (default: :const:`0`). The longitudinal displacement is named :var:`dz` (:var:`ds` in MAD-X); :var:`ds` is not a misalignment attribute, it is ignored with a warning.

**dtheta**
	A *number* specifying the :math:`y`-rotation angle (azimuthal) at the element entry [rad], see :numref:`fig-gen-dispxs`. (default: :const:`0`).

**dphi**
	A *number* specifying the :math:`-x`-rotation angle (elevation) at the entry of the element [rad], see :numref:`fig-gen-dispxy`. (default: :const:`0`).

**dpsi**
	A *number* specifying the :math:`s`-rotation angle (roll) at the element entry [rad], see :numref:`fig-gen-dispxy`. (default: :const:`0`).

Two kinds of misalignments are available for a given element and summed beforehand:

*	The *absolute* misalignments of the element versus its local reference frame, also named *permanent* misalignments, and specified by its :literal:`misalign` attribute. These misalignments are always considered.

*	The *relative* misalignments of the element versus a given sequence, and specified by the sequence *method* :meth:`:misalign` or by the :doc:`errors <mad_cmd_errors>` command. These misalignments are held by the sequence for the element, and are used only by the commands with :literal:`misalign=true`.

The absolute misalignments of the attribute :literal:`misalign` of the element take precedence over the permanent placements of the sequence (:literal:`seq:misalign('place', ...)`), and the absolute and relative misalignments are summed component by component, i.e. they form a single misalignment.

.. _sec.elm.directions:

Directions and misalignments
""""""""""""""""""""""""""""

Four directions are involved when surveying or tracking through the elements of a sequence:

**edir**
	The *element* direction :math:`e = \pm1`, i.e. the attribute :var:`dir` of the sequence. It affects the curvatures (bending angles) and, through the beam direction, the strengths. Setting :math:`e=-1` expresses a sequence like LHCB2 in the same sense and frame as LHCB1.

**sdir**
	The *track* direction :math:`s = \pm1`, i.e. the attribute :var:`dir` of the :doc:`survey <mad_cmd_survey>` or :doc:`track <mad_cmd_track>` command. It affects the lengths.

**tdir**
	The *time* direction :math:`t = e\,s`. It affects the angles.

**bdir**
	The *beam* direction :math:`b = e\,s\,q`, where :math:`q` is the charge of the beam (:const:`1` with the option :var:`nocharge`, the electric fields and the beam-beam using then :literal:`echarge`, the sign of the charge, see :doc:`beam <mad_gen_beam>`). It affects the strengths, i.e. they are multiplied by the charge itself, not by its sign.

The misalignments :var:`dx`, :var:`dy`, :var:`dz`, :var:`dtheta`, :var:`dphi` and :var:`dpsi` are physical placements in the common frame of the machine, hence they are **not** sensitive to :math:`e`, including for an assembly and its named lines: the same misalignments displace the element identically for :math:`e=\pm1`. Only the track direction :math:`s` acts on them, by inverting the transformation when the elements are traversed backward (:math:`s=-1`) so that the exit frame is recovered from the entry frame.

The transverse axes :math:`x` and :math:`y` are shared by both element directions: an element seen from the same side has a single :var:`tilt`, which is therefore **not** sensitive to :math:`e` (as with the MAD-X :literal:`bv` flag). Reversing the velocity reverses the magnetic force, through the beam direction, but not the electric force. For the same reason, the patch elements :var:`translate` (:var:`dx`, :var:`dy`, :var:`dz`) and :var:`srotation`, and the attributes :var:`dx`, :var:`dy`, :var:`dz` and :var:`dpsi` of :var:`changeref`, are not sensitive to :math:`e`, while the angles of :var:`xrotation`, :var:`yrotation` and the attributes :var:`dtheta` and :var:`dphi` of :var:`changeref`, which rotate the :math:`s` axis, are sensitive to :math:`e`. All the patches are inverted when tracking backward.

.. figure:: fig/elm_dsplmnt_xs.jpg
	:name: fig-gen-dispxs
	:align: center

	Displacements in the :math:`(x, s)` plane.

.. figure:: fig/elm_dsplmnt_ys.jpg
	:name: fig-gen-dispys
	:align: center

	Displacements in the :math:`(y, s)` plane.


.. figure:: fig/elm_dsplmnt_xy.jpg
	:name: fig-gen-dispxy
	:align: center

	Displacements in the :math:`(x, y)` plane.

Examples
--------

The following example defines a class of quadrupoles and two families, shows that the attributes are read through the inheritance chain (a change of the class is seen by its children), uses a deferred expression for a strength, sets a flag on one element, and builds a sequence from a beam line repeated three times:

.. code-block:: mad

    local sequence in MAD
    local quadrupole, marker in MAD.element
    local observed in MAD.element.flags
    local mq = quadrupole 'mq' { l=1.5, k1=0.2 }      -- class of quadrupoles
    local qf = mq 'qf' {}                             -- inherits l and k1
    local qd = mq 'qd' { k1=-0.2 }                    -- overrides k1
    print(qf.l, qf.k1, qd.k1, qd.kind)                -- 1.5 0.2 -0.2 quadrupole
    mq.l = 2                                          -- the children follow
    print(qf.l, qd.l, qf:is_instanceOf(mq))           -- 2 2 true
    local knob = { k=0.1 }
    local qx = mq 'qx' { k1 := knob.k }               -- deferred expression
    knob.k = 0.3
    print(qx.k1)                                      -- 0.3
    qf:select(observed)                               -- flag of qf only, not inherited
    print(qf:is_observed(), qd:is_observed())         -- true false
    local cell = qf + marker 'm' {} + qd              -- beam line (qf + m) + qd
    local seq = sequence 'ring' { refer='entry', 3*cell }
    print(#seq, seq.l)                                -- 11 12

The sequence contains the 9 elements of the three cells and its markers :literal:`$start` and :literal:`$end`, and its length is computed from the positions of the elements since it is not given.

The following example places a thin kicker as a sub-element at the centre of a quadrupole, and checks that the tracking gives the same result as the quadrupole split in two halves with the kicker between them. The slicing :literal:`nslice` applies to each part of the body between the sub-elements, i.e. to each half here:

.. code-block:: mad

    local sequence, beam, track in MAD
    local quadrupole, multipole in MAD.element
    local q = quadrupole 'q' { l=2, k1=0.1,           -- thick element with
      multipole 'mk' { sat=0.5, knl={0.001} } }       -- a thin kicker at its centre
    local qh = quadrupole 'qh' { l=1, k1=0.1 }        -- same layout, element by element
    local s1 = sequence 's1' { l=2, refer='entry', q { at=0 } }
    local s2 = sequence 's2' { l=2, refer='entry',
      qh 'qh1' { at=0 }, multipole 'mk' { at=1, knl={0.001} }, qh 'qh2' { at=1 } }
    s1.beam = beam
    s2.beam = beam
    local t1 = track { sequence=s1, X0={x=1e-3}, nslice=4 }
    local t2 = track { sequence=s2, X0={x=1e-3}, nslice=4 }
    print(#q, q[1].sat)                               -- 1 0.5
    print(string.format("%.10e %.10e", t1.px[#t1], t2.px[#t2]))
    -- -1.1373460530e-03 -1.1373460530e-03

The following example uses a :var:`genmap` of zero length to build the first order (paraxial) thin dipole of the MAD-X track, i.e. its thin multipole with :literal:`knl[0]` equal to :literal:`angle` (:math:`k_n`) and :literal:`ksl[0]` (:math:`k_s`): :math:`p_x \mathrel{+}= k_n \delta`, :math:`p_y \mathrel{-}= k_s \delta` with :math:`1+\delta = \sqrt{1+2p_t/\beta+p_t^2}`, and the term in :math:`t` that makes the map symplectic, i.e. the kick of the Hamiltonian :math:`H = -(k_n x - k_s y)\,\delta`. The function :literal:`update` builds the map at the orders of the tracked damaps (:literal:`m[1]:same()`), or at order 8 for the particles. The reference orbit is kept and the frame is not rotated, the survey seeing a straight element. At first order in the angle, a :var:`multipole` with :literal:`knl[1]` equal to :literal:`angle`, which rotates the frame as the survey, is the kick of :math:`H = k_n x\,(1-p_z)` with :math:`p_z = \sqrt{(1+\delta)^2-p_x^2-p_y^2}`, i.e. this map plus the kinematic term :math:`k_n x\,(1+\delta-p_z) \approx k_n x\,(p_x^2+p_y^2)/(2(1+\delta))` neglected by the paraxial approximation.

.. code-block:: mad

    local sequence, beam, track, damap in MAD
    local genmap in MAD.element
    local is_damap in MAD.typeid
    local function thindip (name, kn, ks)            -- first order thin dipole
      local function update (elm, m)                 -- map at the orders of m
        local X = is_damap(m[1]) and m[1]:same() or damap {mo=8}
        for i=1,6 do X[i]:setvar(0, i) end           -- identity map
        local x, y, pt = X.x:copy(), X.y:copy(), X.pt:copy()
        local beta = m.beam.beta
        local dp1 = (1 + 2/beta*pt + pt^2):sqrt()    -- 1 + delta
        X.px = X.px + kn*(dp1-1)                     -- kn delta
        X.py = X.py - ks*(dp1-1)                     -- -ks delta
        X.t  = X.t  - (kn*x - ks*y)*(1/beta+pt)/dp1  -- symplectic
        elm.damap = X
      end
      return genmap(name) { l=0, update=update }
    end
    local seq = sequence 'line' { l=2, refer='entry',
      thindip('d1', 1e-2, 2e-3) { at=1 } }
    seq.beam = beam { particle='proton', pc=1 }
    local _, mp = track { sequence=seq, X0={pt=1e-3}, save=false }
    local _, mm = track { sequence=seq, X0=damap{}, save=false }
    print(mp[1].px, mp[1].py)       -- 1.3708206164184e-05 -2.7416412328367e-06
    print(mm[1].px:get'000001')     -- 0.013712601909996 (kn/beta)

The off-momentum particle gets :math:`p_x = k_n\delta` and :math:`p_y = -k_s\delta`, and the damap :math:`\partial p_x/\partial p_t = k_n/\beta` at :math:`p_t=0`.

Verified properties
-------------------

The conventions of the strengths were checked against their formulas (protons of 10 GeV); the maps of the bodies are checked in :ref:`Verification <sec.dynmap.verif>` of :doc:`Dynamic Maps <mad_phy_dynmap>`:

- **Thin multipole:** with :literal:`knl` and :literal:`ksl` up to the decapole, at :math:`(x,y) = (3, -2)` mm, the kick is :math:`p_x \leftarrow p_x - \mathrm{Re}\,B` and :math:`p_y \leftarrow p_y + \mathrm{Im}\,B` with :math:`B = \sum_n (\text{knl}[n+1] + i\,\text{ksl}[n+1])(x+iy)^n/n!` to the rounding (difference 0 for :math:`\Delta p_x` and :math:`\Delta p_y` of :math:`10^{-3}`).
- **Kickers:** :var:`hkicker` and :var:`vkicker` add :literal:`kick` to :math:`p_x`, respectively :math:`p_y`, and :var:`kicker` adds :literal:`hkick` to :math:`p_x` and :literal:`vkick` to :math:`p_y`, with their signs.
- **RF cavity:** a thin :var:`rfcavity` gives at :math:`t=0` the energy :math:`p_t = qV\sin(2\pi\,\text{lag})/(P_0c)` exactly.

.. rubric:: Footnotes

.. [#f1] In MAD-X, zero-length :var:`sextupole` and :var:`octupole` are valid but may have surprising effects...
.. [#f2] E.g. zero-length :var:`sextupole` must define their strength with :expr:`knl[3]` instead of :var:`k2` to have the expected effect.
.. [#f3] By default :var:`minlen` = :math:`10^{-10}` m.
.. [#f4] This attribute was introduced to ease the translation of MAD-X sequences and may disappear in some future.
.. [#f5] By default bending magnets are ideal bends, that is :expr:`angle = k0*l`
.. [#f6] For compatibility with MAD-X.
.. [#f7] This definition comes from MAD-X default zeroed values such that undefined attribute gives a scale of :const:`1`.
.. [#f8] This element is a generalization of the :var:`matrix` element of MAD-X, to use with care!
.. [#f9] This element allows to switch between sequences during tracking, kind of :expr:`if-then-else` for tracking.
.. [#f10] Remember that flags are *not* inherited nor copied as they are qualifying the object itself.
.. [#f11] Those flags are *not* object flags, but fringe fields flags.
.. [#gorlov] T. Gorlov, *Paraxial optics of charged particles in solenoids*, Phys. Rev. Accel. Beams 23, 034001 (2020). The sign of the exponent :math:`e^{-k^2m_2/2}` in the factor of :math:`Q` of eq. (28) is negative, as required by :math:`T_{\text{entrance}}^{-1} = I\,T_{\text{exit}}\,I` (eq. 21).

.. [#f12] It is the responsibility of the user to ensure that :var:`maper` defines a smaller aperture than the polygon aperture.
