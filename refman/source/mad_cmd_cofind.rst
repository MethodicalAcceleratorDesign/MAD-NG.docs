Cofind
======
.. _ch.cmd.cofind:

The :var:`cofind` command (i.e. closed orbit finder) provides a simple interface to find a closed orbit using the Newton algorithm on top of the :var:`track` command.

Command synopsis
----------------



.. code-block:: lua
	:caption: Synopsis of the :var:`cofind` command with default setup.
	:name: fig-cofind-synop

	mtbl, mflw = cofind { 
		sequence=sequ,	-- sequence (required) 
		beam=nil, 	-- beam (or sequence.beam, required) 
		range=nil,  	-- range of tracking (or sequence.range) 
		dir=nil,  	-- s-direction of tracking (1 or -1) 
		s0=nil,  	-- initial s-position offset [m]
		X0=nil,  	-- initial coordinates (or damap, or beta block) 
		O0=nil,  	-- initial coordinates of reference orbit 
		deltap=nil,  	-- initial deltap(s) 
		nturn=nil,  	-- number of turns to track 
		nslice=nil,  	-- number of slices (or weights) for each element 
		mapdef=true,  	-- setup for damap (or list of, true => {}) 
		method=nil,  	-- method or order for integration (1 to 8) 
		model=nil,  	-- model for integration ('DKD' or 'TKT') 
		implicit=nil,  	-- slice implicit elements too (e.g. plots) 
		misalign=nil,  	-- consider misalignment 
		fringe=nil,  	-- enable fringe fields (see element.flags.fringe) 
		radiate=nil,  	-- radiate at slices 
		totalpath=nil,  -- variable 't' is the totalpath 
		save=false,  	-- create mtable and save results 
		title=nil,  	-- title of mtable (default seq.name) 
		observe=nil,  	-- save only in observed elements (every n turns) 
		savesel=nil,  	-- save selector (predicate) 
		savemap=nil,  	-- save damap in the column __map 
		atentry=nil,  	-- action called when entering an element 
		atslice=nil,  	-- action called after each element slices 
		atexit=nil,  	-- action called when exiting an element 
		ataper=nil,  	-- action called when checking for aperture 
		atsave=nil,  	-- action called when saving in mtable 
		atdebug=fnil,  	-- action called when debugging the element maps 
		costp=1e-8,	-- relative finite differences step for jacobian 
		coitr=25,  	-- maximum number of iterations 
		cotol=1e-8,  	-- closed orbit tolerance (i.e.|dX|) 
		O1=0,  		-- optional final coordinates translation 
		info=nil,  	-- information level (output on terminal) 
		debug=nil, 	-- debug information level (output on terminal) 
		usrdef=nil,  	-- user defined data attached to the mflow 
		mflow=nil,  	-- mflow, exclusive with other attributes 
	}

The :var:`cofind` command format is summarized in :numref:`fig-cofind-synop`, including the default setup of the attributes. Most of these attributes are set to :const:`nil` by default, meaning that :var:`cofind` relies on the :var:`track` command defaults.
The :var:`cofind` command supports the following attributes:

.. _cofind.attr:

**sequence**
	The *sequence* to track. (no default, required). 

	Example: :expr:`sequence = lhcb1`.

**beam**
	The reference *beam* for the tracking. If no beam is provided, the command looks for a beam attached to the sequence, i.e. the attribute :literal:`seq.beam`. (default: :const:`nil`)

	Example: :expr:`beam = beam 'lhcbeam' { beam-attributes }`. [#f1]_

**range**
	A *range* specifying the span of the sequence track. If no range is provided, the command looks for a range attached to the sequence, i.e. the attribute :attr:`seq.range`. (default: :const:`nil`). 

	Example: :expr:`range = "S.DS.L8.B1/E.DS.R8.B1"`.

**dir**
	The :math:`s`-direction of the tracking: :const:`1` forward, :const:`-1` backward. (default: :const:`nil`). 

	Example: :expr:`dir = -1`.

**s0**
	A *number* specifying the initial :math:`s`-position offset. (default: :const:`nil`). 

	Example: :expr:`s0 = 5000`.

**X0**
	A *mappable* (or a list of *mappable*) specifying initial coordinates :literal:`{x,px,y,py, t,pt}`, damap, or beta block for each tracked object, i.e. particle or damap. The beta blocks are converted to damaps, while the coordinates are converted to damaps only if :literal:`mapdef` is specified, but both will use :literal:`mapdef` to setup the damap constructor. Each tracked object may also contain a :var:`beam` to override the reference beam, and a *logical* :literal:`nosave` to discard this object from being saved in the mtable. (default: :const:`nil`). 

	Example: :expr:`X0 = { x=1e-3, px=-1e-5 }`.

**O0**
	A *mappable* specifying initial coordinates :literal:`{x,px,y,py,t,pt}` of the reference orbit around which X0 definitions take place. If it has the attribute :expr:`cofind == true`, it will be used as an initial guess to search for the reference closed orbit. (default: :const:`0` ). 

	Example: :expr:`O0 = { x=1e-4, px=-2e-5, y=-2e-4, py=1e-5 }`.

**deltap**
	A *number* (or list of *number*) specifying the initial :math:`\delta_p` to convert (using the beam) and add to the :literal:`pt` of each tracked particle or damap. (default::const:`nil`). 

	Example: :expr:`s0 = 5000`.

**nturn**
	A *number* specifying the number of turn to track. (default: :const:`nil`). 

	Example: :expr:`nturn = 2`.

**nstep**
	A *number* specifying the number of element to track. A negative value will track all elements. (default: :const:`nil`). 

	Example: :expr:`nstep = 1`.

**nslice**
	A *number* specifying the number of slices or an *iterable* of increasing relative positions or a *callable* :literal:`(elm, mflw, lw)` returning one of the two previous kind of positions to track in the elements. The arguments of the callable are in order, the current element, the tracked map flow, and the length weight of the step. This attribute can be locally overridden by the element. (default: :const:`nil`). 

	Example: :expr:`nslice = 5`.

**mapdef**
	A *logical* or a *damap* specification as defined by the :doc:`DAmap <mad_mod_diffmap>` module to track DA maps instead of particles coordinates. A value of :const:`true` is equivalent to invoke the *damap* constructor with :literal:`{}` as argument. A value of :const:`false` or :const:`nil` disable the use of damaps and force :var:`cofind` to replace each particles or damaps by seven particles to approximate their Jacobian by finite difference. (default: :const:`true`). 

	Example: :expr:`mapdef = { xy=2, pt=5 }`.

**method**
	A *number* specifying the order of integration from 1 to 8, or a *string* specifying a special method of integration. Odd orders are rounded to the next even order to select the corresponding Yoshida or Boole integration schemes. The special methods are :literal:`simple` (equiv. to :literal:`DKD` order 2), :literal:`collim` (equiv. to :literal:`MKM` order 2), and :literal:`teapot` (Teapot splitting order 2). (default: :const:`nil`). 

	Example: :expr:`method = 'teapot'`.

**model**
	A *string* specifying the integration model, either :literal:`'DKD'` for *Drift-Kick-Drift* thin lens integration or :literal:`'TKT'` for *Thick-Kick-Thick* thick lens integration. [#f2]_ (default: :const:`nil`) 

	Example: :expr:`model = 'DKD'`.

**implicit**
	A *logical* indicating that implicit elements must be sliced too, e.g. for smooth plotting. (default: :const:`nil`). 

	Example: :expr:`implicit = true`.

**misalign**
	A *logical* indicating that misalignment must be considered. (default: :const:`nil`). 

	Example: :expr:`misalign = true`.

**fringe**
	A *logical* indicating that fringe fields must be considered or a *number* specifying a bit mask to apply to all elements fringe flags defined by the element module. The value :const:`true` is equivalent to the bit mask , i.e. allow all elements (default) fringe fields. (default: :const:`nil`). 

	Example: :expr:`fringe = false`.

**radiate**
	A *logical* enabling or disabling the radiation or the *string* specifying the :literal:`'average'` type of radiation. The value :const:`true` is equivalent to :literal:`'average'` and the value :literal:`'quantum'` is converted to :literal:`'average'`. (default: :const:`nil`). 

	Example: :expr:`radiate = 'average'`.

**totalpath**
	A *logical* indicating to use the totalpath for the fifth variable :literal:`'t'` instead of the local path, i.e. :math:`t=-cT` with :math:`T` the total time of flight (:math:`-s/\beta` for the reference particle), while the local path is :math:`t=s/\beta_0-cT`. (default: :const:`nil`). 

	Example: :expr:`totalpath = true`.

**save**
	A *logical* specifying to create a *mtable* and record tracking information at the observation points. The :literal:`save` attribute can also be a *string* specifying saving positions in the observed elements: :literal:`"atentry"`, :literal:`"atslice"`, :literal:`"atexit"` (i.e. :const:`true`), :literal:`"atbound"` (i.e. entry and exit), :literal:`"atbody"` (i.e. slices and exit) and :literal:`"atall"`. (default: :const:`false`). 

	Example: :expr:`save = false`.

**title**
	A *string* specifying the title of the *mtable*. If no title is provided, the command looks for the name of the sequence, i.e. the attribute :literal:`seq.name`. (default: :const:`nil`). 

	Example: :expr:`title = "track around IP5"`.

**observe**
	A *number* specifying the observation points to consider for recording the tracking information. A zero value will consider all elements, while a positive value will consider selected elements only, checked with method :meth:`:is_observed`, every :literal:`observe`\ :math:`>0` turns. (default: :const:`nil`). 

	Example: :expr:`observe = 1`.

**savesel**
	A *callable* :literal:`(elm, mflw, lw, islc)` acting as a predicate on selected elements for observation, i.e. the element is discarded if the predicate returns :const:`false`. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :const:`nil`) 

	Example: :expr:`savesel = \\e -> mylist[e.name] ~= nil`.

**savemap**
	A *logical* indicating to save the damap in the column :literal:`__map` of the *mtable*. (default: :const:`nil`). 

	Example: :expr:`savemap = true`.

**atentry**
	A *callable* :literal:`(elm, mflw, 0, -1)` invoked at element entry. The arguments are in order, the current element, the tracked map flow, zero length and the slice index :const:`-1`. (default: :const:`nil`). 

	Example: :expr:`atentry = myaction`.

**atslice**
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element slice. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :const:`nil`). 

	Example: :expr:`atslice = myaction`.

**atexit** 
	A *callable* :literal:`(elm, mflw, 0, -2)` invoked at element exit. The arguments are in order, the current element, the tracked map flow, zero length and the slice index . (default: :const:`nil`). 

	Example: :expr:`atexit = myaction`.

**ataper**
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element aperture checks, by default at last slice. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. If a particle or a damap hits the aperture, then its :expr:`status="lost"` and it is removed from the list of tracked items. (default: :const:`fnil`). 

	Example: :expr:`ataper = myaction`.

**atsave**
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element saving steps, by default at exit. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :const:`nil`). 

	Example: :expr:`atsave = myaction`.

**atdebug**
	A *callable* :literal:`(elm, mflw, lw, [msg], [...])` invoked at the entry and exit of element maps during the integration steps, i.e. within the slices. The arguments are in order, the current element, the tracked map flow, the length weight of the integration step and a *string* specifying a debugging message, e.g. :literal:`"map_name:0"` for entry and :literal:`":1"` for exit. If the level :literal:`debug` :math:`\geq 4` and :literal:`atdebug` is not specified, the default *function* :literal:`mdump` is used. In some cases, extra arguments could be passed to the method. (default: :const:`fnil`). 

	Example: :expr:`atdebug = myaction`.

**costp**
	A *number* specifying the relative finite difference step to approximate the Jacobian when damaps are disabled (:literal:`mapdef=false`), i.e. the step is :literal:`costp` times the norm of the coordinates, or :literal:`max(costp, cotol)` for null coordinates. (default: :const:`1e-8`). 

	Example: :expr:`costp = 1e-10`.

**coitr**
	A *number* specifying the maximum number of iteration. If this threshold is reached, all the remaining tracked objects are tagged as :literal:`"unstable"` and a warning is emitted. (default: 25). 

	Example: :expr:`coitr = 5`.

**cotol**
	A *number* specifying the closed orbit tolerance. If all coordinates update of a particle or a damap are smaller than :literal:`cotol`, then it is tagged as :literal:`"stable"`. (default: :const:`1e-8`). 

	Example: :expr:`cotol = 1e-6`.

**O1**
	A *mappable* specifying the coordinates :literal:`{x,px,y,py,t,pt}` to *subtract* to the final coordinates of the particles or the damaps, i.e. a translation forced at the end of the tracking before the closure, the orbit found satisfies :math:`X_1 = X_0 + O_1`. It allows e.g. to turn a linac into a ring. Each tracked object can hold its own :literal:`O1` and :literal:`rfdf`: with :literal:`rfdf` :math:`=e`, the orbit is the fixed point of the ring with all the RF frequencies scaled by :math:`1+e`, i.e. :literal:`t` is shifted per turn by :math:`\text{sdir}\,l/\beta\,e/(1+e)` with the relative time (:literal:`totalpath=false`), or closed modulo the RF period scaled by :math:`1/(1+e)` with the total path. (default: :const:`0`). 

	Example: :expr:`O1 = { t=100, pt=10 }`.

**info**
	A *number* specifying the information level to control the verbosity of the output on the console. (default: :const:`nil`). 

	Example: :expr:`info = 2`.

**debug**
	A *number* specifying the debug level to perform extra assertions and to control the verbosity of the output on the console. (default: :const:`nil`). 

	Example: :expr:`debug = 2`.

**usrdef**
	Any user defined data that will be attached to the tracked map flow, which is internally passed to the elements method :literal:`:track` and to their underlying maps. (default: :const:`nil`). 

	Example: :expr:`usrdef = { myvar=somevalue }`.

**mflow** 
	A *mflow* containing the current state of a :var:`track` command. If a map flow is provided, all attributes are discarded except :literal:`nstep`, :literal:`info` and :literal:`debug`, as the command was already set up upon its creation. (default: :const:`nil`). 

	Example: :expr:`mflow = mflow0`.

The :var:`cofind` command stops when all particles or damap are tagged as :literal:`"stable"`, :literal:`"unstable"`, :literal:`"singular"` or :literal:`"lost"`. The :var:`cofind` command returns the following objects in this order:

**mtbl**
	A *mtable* corresponding to the TFS table of the :var:`track` command where the :literal:`status` column may also contain the new values :literal:`"stable"`, :literal:`"unstable"` or :literal:`"singular"`.

**mflw**
	A *mflow* corresponding to the map flow of the :var:`track` command. The particles or damaps :literal:`status` are tagged and ordered by :literal:`"stable"`, :literal:`"unstable"`, :literal:`"singular"`, :literal:`"lost"` and :literal:`id`.

Cofind mtable
-------------
.. _sec.cofind.mtable:

The :var:`cofind` command returns the :var:`track` *mtable* unmodified except for the :literal:`status` column. The tracked objects id will appear once per iteration at the :literal:`\$end` marker, and other defined observation points if any, until they are removed from the list of tracked objects.

Examples
--------

The closed orbit of a FODO cell with a horizontal kicker:

.. code-block:: lua

    local sequence, beam, cofind in MAD
    local quadrupole, hkicker in MAD.element
    local printf in MAD.utility
    local seq = sequence 'fodo' { l=10, refer='entry',
      quadrupole 'qf' { at=0, l=1, k1= 0.3 },
      hkicker    'hk' { at=2, kick=1e-4 },
      quadrupole 'qd' { at=5, l=1, k1=-0.3 },
    }
    seq.beam = beam { particle='proton', energy=450 }
    local _, mflw = cofind { sequence=seq }
    local m = mflw[1]                                 -- damap of the closed orbit
    printf("%s %.4e %.4e\n", m.status, m.x:get0(), m.px:get0())
                                          -- stable 7.5523e-04 7.8578e-05

.. [#f1] Initial coordinates :var:`X0` may override it by providing a beam per particle or damap. 
.. [#f2] The :literal:`TKT` scheme (Yoshida) is automatically converted to the :literal:`MKM` scheme (Boole) when appropriate.
