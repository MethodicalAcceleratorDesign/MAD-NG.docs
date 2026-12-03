Survey
======
.. _ch.cmd.survey:

The :literal:`survey` command provides a simple interface to the *geometric* tracking code. [#f1]_ The geometric tracking can be used to place the elements of a sequence in the global reference system in :numref:`fig-phy-grs`.

.. _fig.survey.synop:

.. code-block:: lua
    :caption: Synopsis of the :literal:`survey` command with default setup.
    :name: fig-surv-synop

    mtbl, mflw [, eidx, elm] = survey { 
        sequence=sequ,  -- sequence (required) 
        range=nil,      -- range of tracking (or sequence.range) 
        dir=1,          -- s-direction of tracking (1 or -1) 
        s0=0,           -- initial s-position offset [m] 
        X0=0,           -- initial coordinates x, y, z [m] 
        A0=0,           -- initial angles theta, phi, psi [rad] or matrix W0 
        W0=nil,         -- initial orientation matrix (alias of A0, precedence)
        nturn=1,        -- number of turns to track 
        nstep=-1,       -- number of elements to track 
        nslice=1,       -- number of slices (or weights) for each element 
        implicit=false, -- slice implicit elements too (e.g. plots) 
        misalign=false, -- consider misalignment 
        save=true,      -- create mtable and save results 
        observe=0,      -- save only in observed elements (every n turns) 
        reserve=0,      -- preallocate n rows (0: guess) 
        ccs=false,      -- add the columns of the CERN Coordinate System 
        savesel=fnil,   -- save selector (predicate) 
        savemap=false,  -- save the orientation matrix W in the column __map 
        atentry=fnil,   -- action called when entering an element 
        atslice=fnil,   -- action called after each element slices 
        atexit=fnil,    -- action called when exiting an element 
        atsave=fnil,    -- action called when saving in mtable 
        atdebug=fnil,   -- action called when debugging the element maps 
        info=nil,       -- information level (output on terminal) 
        debug=nil,      -- debug information level (output on terminal) 
        usrdef=nil,     -- user defined data attached to the mflow 
        mflow=nil,      -- mflow, exclusive with other attributes except nstep 
    }

.. _sec.survey.synop:

Command synopsis
----------------

The :literal:`survey` command format is summarized in :numref:`fig.survey.synop`, including the default setup of the attributes. The :literal:`survey` command supports the following attributes:

.. _survey.attr:

**sequence**
	 The *sequence* to survey. (no default, required). 
 	
	 Example: :expr:`sequence = lhcb1`.

**range** 
	 A *range* specifying the span of the sequence survey. If no range is provided, the command looks for a range attached to the sequence, i.e. the attribute :literal:`seq.range`. (default: :const:`nil`). 
	 
	 Example: :expr:`range = "S.DS.L8.B1/E.DS.R8.B1"`.

**dir** 
	 The :math:`s`-direction of the tracking: :const:`1` forward, :const:`-1` backward. (default: :const:`1`) This is the track direction *sdir*, see :ref:`Directions and misalignments <sec.elm.directions>`. 

	 Example: :expr:`dir = -1`.

**s0** 
	 A *number* specifying the initial :math:`s`-position offset. (default: :const:`0` [m]). 

	 Example: :expr:`s0 = 5000`.

**X0** 
	 A *mappable* specifying the initial global coordinates :literal:`{x,y,z}` [m], given by keys or by position. (default: :const:`0`). 

	 Example: :expr:`X0 = { x=100, y=-50 }`

**A0** 
	 A *mappable* specifying the initial global angles :literal:`{theta,phi,psi}` [rad], given by keys or by position, or a 3x3 orientation *matrix* :literal:`W0`. [#f2]_ (default: :const:`0`). 

	 Example: :expr:`A0 = { theta=deg2rad(30) }`

**W0** 
	 A 3x3 orientation *matrix* specifying the initial orientation, i.e. an alias of :literal:`A0` given as a matrix, with precedence over :literal:`A0`. [#f2]_ (default: :const:`nil`). 

	 Example: :expr:`W0 = mtbl.__map[1]`, the orientation saved by a previous survey with :expr:`savemap=true`.

**nturn** 
	 A *number* specifying the number of turns to track. (default: :const:`1`). 

	 Example: :expr:`nturn = 2`.

**nstep** 
	 A *number* specifying the number of elements to track. A negative value will track all elements of the range for all the turns. When the command stops before the end, it returns the index of the last element and the element, and the survey can be resumed with the attribute :literal:`mflow`. (default: :const:`-1`). 

	 Example: :expr:`nstep = 1`.

**nslice** 
	 A *number* specifying the number of slices or an *iterable* of length weights or a *callable* :literal:`(elm, mflw, lw)` returning one of the two previous forms, see :doc:`Integrators <mad_phy_integrators>`. The arguments of the callable are in order, the current element, the tracked map flow, and the length weight of the step. This attribute can be locally overridden by the element. (default: :const:`1`). 

	 Example: :expr:`nslice = 5`.

**implicit** 
	 A *logical* indicating that implicit elements must be sliced too, e.g. for smooth plotting. (default: :const:`false`). 

	 Example: :expr:`implicit = true`.

**misalign** 
	 A *logical* indicating that the misalignments of the elements (alignment errors) must be considered. (default: :const:`false`). 

	 Example: :expr:`misalign = true`.

**save** 
	 A *logical* specifying to create a *mtable* and record tracking information at the observation points. The :literal:`save` attribute can also be a *string* naming a slice selector, see the :ref:`slice selectors <sec.track.slcsel>` of the :var:`track` command, specifying the saving positions in the observed elements, e.g. :literal:`"atentry"`, :literal:`"atslice"`, :literal:`"atexit"` (i.e. :const:`true`), :literal:`"atbound"` or :literal:`"atall"`. (default: :const:`true`). 

	 Example: :expr:`save = false`.

**observe** 
	 A *number* specifying the observation points to consider for recording the tracking information. A zero value will consider all elements, while a positive value will consider the observed elements only, checked with method :literal:`:is_observed`, every :literal:`observe` :math:`>0` turns. (default: :const:`0`). 

	 Example: :expr:`observe = 1`.

**reserve**
    A *number* specifying the number of rows to preallocate in the mtable, :const:`0` lets the command guess it. (default: :const:`0`). 

    Example: :expr:`reserve = 10000`.

**ccs**
    A *logical* adding to the mtable the generated columns of the CERN Coordinate System (CCS), the geodetic reference frame used by the surveyors at CERN, computed from the global frame of MAD: :math:`X_{ccs}=-x`, :math:`Y_{ccs}=z`, :math:`Z_{ccs}=y` [m], the horizontal bearing :math:`\text{Gisement}=-\theta\,400/(2\pi)` [gon], the slope :math:`\text{PenteZ}=-\phi` and the roll :math:`\text{TiltZ}=\psi` [rad]. To obtain the coordinates of a machine in the CCS, give the initial position :literal:`X0` and angles :literal:`A0` of its start in the global frame of MAD. (default: :const:`false`). 

    Example: :expr:`ccs = true`.

**savesel** 
	 A *callable* :literal:`(elm, mflw, lw, islc)` selecting the steps where to save in the mtable, replacing the slice selector given by :literal:`save`, see :ref:`slice selectors <sec.track.slcsel>`. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. The predicate is also called once without element (:literal:`elm=nil`) and with each kind of slice index to determine the steps to consider, hence it must handle :literal:`elm=nil`. (default: :literal:`fnil`) 
	
	 Example: :expr:`savesel = \\e,_,_,i -> i == -2 and (not e or mylist[e.name] ~= nil)`, i.e. at exit of the elements of :literal:`mylist`.

**savemap** 
	 A *logical* indicating to save a copy of the orientation matrix :literal:`W` in the column :literal:`__map` of the *mtable*. (default: :const:`false`). 

	 Example: :expr:`savemap = true`.

**atentry** 
	 A *callable* :literal:`(elm, mflw, lw, islc)` invoked at the entry of the elements, before and after the entry patches. The arguments are in order, the current element, the tracked map flow, the direction :literal:`lw` (:math:`\pm 1`) and the slice index :literal:`islc`, i.e. :literal:`-1` before the entry patches and :literal:`-3` after them (only :literal:`-1` for the patches, and never called for the markers). (default: :literal:`fnil`). 

	 Example: :expr:`atentry = myaction`.

**atslice** 
	 A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element slice. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :literal:`fnil`). 

	 Example: :expr:`atslice = myaction`.

**atexit** 
	 A *callable* :literal:`(elm, mflw, lw, islc)` invoked at the exit of the elements, before and after the exit patches. The arguments are in order, the current element, the tracked map flow, the opposite direction :literal:`lw` (:math:`\mp 1`) and the slice index :literal:`islc`, i.e. :literal:`-4` before the exit patches and :literal:`-2` after them (only :literal:`-2` for the patches and the markers, see :ref:`slice selectors <sec.track.slcsel>`). (default: :literal:`fnil`). 

	 Example: :expr:`atexit = myaction`.

**atsave** 
	 A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element saving steps, by default at exit. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :literal:`fnil`). 

	 Example: :expr:`atsave = myaction`.

**atdebug** 
	 A *callable* :literal:`(elm, mflw, lw, [msg], [...])` invoked at the entry and exit of element maps during the integration steps, i.e. within the slices. The arguments are in order, the current element, the tracked map flow, the length weight of the integration step and a *string* specifying a debugging message, e.g. :literal:`"map_name:0"` for entry and :literal:`":1"` for exit. If the level :literal:`debug` :math:`\geq 4` and :literal:`atdebug` is not specified, the default *function* :literal:`mdump` is used. In some cases, extra arguments could be passed to the method. (default: :literal:`fnil`). 

	 Example: :expr:`atdebug = myaction`.
	 
**info**
	 A *number* specifying the information level to control the verbosity of the output on the console. (default: :const:`nil`). 

	 Example: :expr:`info = 2`.

**debug**
	 A *number* specifying the debug level to perform extra assertions and to control the verbosity of the output on the console. (default: :const:`nil`). 

	 Example: :expr:`debug = 2`.

**usrdef** 
	 Any user defined data that will be attached to the tracked map flow, which is internally passed to the elements method :meth:`:survey` and to their underlying maps. (default: :const:`nil`). 

	 Example: :expr:`usrdef = { myvar=somevalue }`.

**mflow** 
	 A *mflow* containing the current state of a :literal:`survey` command. If a map flow is provided, all attributes are discarded except :literal:`nstep` and :literal:`info`, as the command was already set up upon its creation. (default: :const:`nil`). 

	 Example: :expr:`mflow = mflow0`.


The :literal:`survey` command returns the following objects in this order:

**mtbl** 
	A *mtable* corresponding to the TFS table of the :literal:`survey` command.

**mflw** 
	A *mflow* corresponding to the map flow of the :literal:`survey` command.

**eidx**
	 An optional *number* corresponding to the index in the sequence of the last element surveyed when :literal:`nstep` stopped the command before the end of the :literal:`range`. (:const:`nil` otherwise).

**elm**
	 An optional *element* corresponding to the last element surveyed, e.g. an implicit drift. (:const:`nil` otherwise).

Survey mtable
-------------
.. _sec.survey.mtable:

The :literal:`survey` command returns a *mtable* where the information described hereafter is the default list of fields written to the TFS files. [#f3]_ 

The header of the *mtable* contains the fields in the default order:

**name**
	 The name of the sequence, i.e. :literal:`seq.name`.
**type**
	 The type of the *mtable*, i.e. :literal:`"survey"`.
**origin**
	 The origin of the application that created the *mtable*, e.g. :literal:`"MAD 1.2.0 OSX 64"`.
**date**
	 The date of the creation of the *mtable*, e.g. :literal:`"16/11/26"`.
**time**
	 The time of the creation of the *mtable*, e.g. :literal:`"19:18:36"`.
**refcol**
	 The reference *column* for the *mtable* dictionary, i.e. :literal:`"name"`.
**direction**
	 The value of the command attribute :literal:`dir`.
**observe**
	 The value of the command attribute :literal:`observe`.
**implicit**
	 The value of the command attribute :literal:`implicit`.
**misalign**
	 The value of the command attribute :literal:`misalign`.

The *mtable* has also the attributes :literal:`range` and :literal:`reserve`, [#f4]_ and :literal:`__seq`, the *sequence* from the command attribute :var:`sequence`. [#f5]_

The core of the *mtable* contains the columns in the default order:

**name**
	 The name of the element.
**kind**
	 The kind of the element.
**s**
	 The :math:`s`-position of the row, i.e. at the position of the slice in the element, cumulated over the turns and offset by :literal:`s0` [m].
**l**
	 The length from the start of the element to the position of the row [m], i.e. :const:`0` at entry and the length of the element at exit (signed by the :math:`s`-direction).
**angle**
	 The bending angle from the start of the element to the position of the row [rad].
**tilt**
	 The tilt of the element [rad].
**x**
	 The global coordinate :math:`x` at the :math:`s`-position [m].
**y**
	 The global coordinate :math:`y` at the :math:`s`-position [m].
**z**
	 The global coordinate :math:`z` at the :math:`s`-position [m].
**theta**
	 The global angle :math:`\theta` at the :math:`s`-position [rad].
**phi**
	 The global angle :math:`\phi` at the :math:`s`-position [rad].
**psi**
	 The global angle :math:`\psi` at the :math:`s`-position [rad].
**slc**
	 The slice index ranging from :literal:`-4` to :literal:`nslice`, see the :ref:`slice selectors <sec.track.slcsel>` of the :var:`track` command.
**turn**
	 The turn number, starting at :const:`1`.
**tdir**
	 The :math:`t`-direction of the tracking in the element, i.e. the product of the :math:`s`-direction :literal:`dir` and of the direction of the sequence :literal:`seq.dir`.
**eidx**
	 The index of the element in the sequence, or this index plus (or minus) :const:`0.5` for an implicit drift following the element in the :math:`s`-direction.
**sidx**
	 The index of the sub-element in the element, :const:`0` for the element itself.
**__map**
	 The orientation *matrix* at the :math:`s`-position, only if :literal:`savemap` is set. [#f5]_

The angles :math:`\theta` and :math:`\psi` are continuous along the survey, i.e. they are not wrapped to :math:`[-\pi,\pi]` and can exceed :math:`2\pi` for a ring. The *mtable* has also the computed column :literal:`ename`, which returns the element of the sequence corresponding to the row, and the computed columns of the CERN Coordinate System if :literal:`ccs` is set: :literal:`Xccs`, :literal:`Yccs`, :literal:`Zccs`, :literal:`PenteZ`, :literal:`TiltZ` and :literal:`Gisement`.

Geometrical tracking
--------------------

:numref:`fig.survey.trkslc` presents the scheme of the geometrical tracking through an element sliced with :literal:`nslice=3`. The actions :literal:`atentry` (index :literal:`-1` before the entry patches, index :literal:`-3` after the entry patches), :literal:`atslice` (indexes :literal:`0..3` in the body), and :literal:`atexit` (index :literal:`-4` before the exit patches, index :literal:`-2` after the exit patches) are reversed between the forward tracking (:literal:`dir=1` with increasing :math:`s`-position) and the backward tracking (:literal:`dir=-1` with decreasing :math:`s`-position). By default, the action :literal:`atsave` is attached to the exit slice, and hence it is also reversed in the backward tracking. The elements have the same steps as in the :var:`track` command, hence the *mtables* of both commands have the same rows, and a marker has a single step, its exit (index :literal:`-2`), see :ref:`slice selectors <sec.track.slcsel>`.


.. _fig.survey.trkslc:
.. figure:: fig/dyna-trck-slice-crop.png

	Geometrical tracking with slices.

Slicing
"""""""

The slicing can take three different forms:

	*	 A *number* of the form :literal:`nslice=`:math:`N` that specifies the number of slices with indexes :literal:`0..N`. This defines a uniform slicing with slice length :math:`l_{\text{slice}} = l_{\text{elem}}/N`.

	*	 An *iterable* of the form :literal:`nslice={lw_1,lw_2,..,lw_N}` with :math:`\sum_i lw_i=1` that specifies the fraction of length of each slice with indexes :literal:`0..N` where :math:`N=`\ :literal:`#nslice`. This defines a non-uniform slicing with a slice length of :math:`l_i = lw_i\times l_{\text{elem}}`.

	*	 A *callable* :literal:`(elm, mflw, lw)` returning one of the two previous forms of slicing. The arguments are in order, the current element, the tracked map flow, and the length weight of the step, which should allow to return a user-defined element-specific slicing. 


The surrounding :literal:`P` and :literal:`P`\ :math:`^{-1}` maps represent the patches applied around the body of the element to change the frames, after the :literal:`atentry` and before the :literal:`atexit` actions:

	*	 The misalignment of the element to move from the *global frame* to the *element frame* if the command attribute :literal:`misalign` is set to :const:`true`.

	*	 The tilt of the element to move from the element frame to the *tilted frame* if the element attribute :literal:`tilt` is non-zero. The :literal:`atslice` actions take place in this frame.

These patches do not change the global frame per se, but they may affect the way that other components change the global frame, e.g. the tilt combined with the angle of a bending element.

Sub-elements
""""""""""""

The :literal:`survey` command takes sub-elements into account, mainly for compatibility with the :var:`track` command. In this case, the slicing specification is taken between sub-elements, e.g. 3 slices with 2 sub-elements gives a final count of 9 slices. It is possible to adjust the number of slices between sub-elements with the third form of slicing specifier, i.e. by using a callable where the length weight argument is between the current (or the end of the element) and the last sub-elements (or the start of the element).

Examples
--------

The following example builds a ring of 8 cells with 16 bending magnets of angle :math:`2\pi/16`, surveys it, checks that it closes, and writes some columns of the *mtable* into the TFS file :literal:`ring_survey.tfs`:

.. code-block:: lua

    local sequence, survey in MAD
    local sbend, quadrupole in MAD.element
    local pi in MAD.constant

    local b  = sbend      'b'  { l=2, angle=2*pi/16 }
    local qf = quadrupole 'qf' { l=1 }
    local qd = quadrupole 'qd' { l=1 }
    local cell = sequence 'cell' { l=10, refer='entry',
      qf {at=0}, b {at=2}, qd {at=5}, b {at=7} }
    local ring = sequence 'ring' { 8*cell }

    local mtbl = survey { sequence=ring }
    local n = #mtbl -- 66 rows
    print(mtbl.x[n], mtbl.z[n], mtbl.theta[n]/(2*pi)) -- ~0 ~0 -1
    mtbl:write('ring_survey', {'name','s','x','z','theta'})

A positive bending angle decreases :math:`\theta`, hence the final value :math:`-2\pi` (the angles are not wrapped).

Verified properties
-------------------

The following properties of :var:`survey` were checked on a line with tilted bends, an :literal:`xrotation`, a tilted quadrupole with an angle, a :literal:`changeref`, a true parallel :var:`rbend` and an :literal:`srotation`, starting at :literal:`X0={x=10, y=-3, z=100}` and :literal:`A0={theta=1, phi=0.2, psi=0.1}`. The geometric maps themselves are checked in :doc:`Geometric Maps <mad_phy_geomap>`.

- **CERN Coordinate System:** along the straight segments, the bearing of the motion measured clockwise from :math:`+Y_{ccs}` toward :math:`+X_{ccs}` equals :literal:`Gisement` (converted from gon) to :math:`6\cdot 10^{-15}` rad. Its elevation equals :math:`-` :literal:`PenteZ` to :math:`7\cdot 10^{-16}` rad, i.e. :literal:`PenteZ` is positive for a descending beam.
- **Initial orientation:** :literal:`A0` given by its angles and :literal:`W0` given by the matrix :expr:`matrix(3):rotzxy(-phi, theta, psi)` give the same tables to :math:`4.4\cdot 10^{-16}`.
- **Resume:** a survey started with :literal:`X0`, :literal:`W0` (the column :literal:`__map` of :literal:`savemap=true`) and :literal:`s0` of a saved row reproduces the remaining rows of the complete survey to :math:`2.2\cdot 10^{-16}`. A range starting at an element begins at its entry, hence the saved row must be the one before the element (e.g. its implicit drift), not the exit of the previous explicit element.
- **Continuity of the angles:** for a ring of 4 bends of :math:`\pi/2`, :math:`\theta` reaches :math:`-3\cdot 2\pi` after 3 turns. The unwrapping takes the value closest to the previous row, hence it is ambiguous when the angle changes by :math:`\pi` or more between two rows, e.g. a ring of 2 bends of :math:`\pi` ends at :math:`+2\cdot 2\pi` instead of :math:`-6\pi`. Slices (:literal:`nslice`) with :literal:`save='atslice'` restore the continuity.
- **Angles and matrix:** the angles extracted from :math:`W` rebuild :math:`W` to :math:`2.2\cdot 10^{-16}` for 2000 random orientations, also for :math:`\phi` within :math:`10^{-12}` of :math:`\pm\pi/2`, where :math:`\theta` and :math:`\psi` are not unique but :math:`W` is.

.. rubric:: Footnotes

.. [#f1] MAD-NG implements only two tracking codes denominated the *geometric* and *dynamic* tracking.
.. [#f2] An orientation matrix can be obtained from the 3 angles with :literal:`W=matrix(3):rotzxy(-phi,theta,psi)`
.. [#f3] The output of mtable in TFS files can be fully customized by the user.
.. [#f4] This field is not saved in the TFS table by default.
.. [#f5] Fields and columns starting with two underscores are protected data and never saved to TFS files.
