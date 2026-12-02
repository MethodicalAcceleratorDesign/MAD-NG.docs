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
		sequence=sequ,  -- sequence (required)
		beam=nil,       -- beam (or sequence.beam, required)
		range=nil,      -- range of tracking (or sequence.range)
		dir=nil,        -- s-direction of tracking (1 or -1)
		s0=nil,         -- initial s-position offset [m]
		X0=nil,         -- initial coordinates (or damap, or beta block)
		O0=nil,         -- initial coordinates of reference orbit
		deltap=nil,     -- initial deltap(s)
		nturn=nil,      -- number of turns to track
		nslice=nil,     -- number of slices (or weights) for each element
		method=nil,     -- method or order for integration (1 to 8)
		model=nil,      -- model for integration ('DKD' or 'TKT')
		mapdef=true,    -- setup for damap (or list of, true => {xy=1})
		secnmul=nil,    -- maximum number of curved multipoles for bends
		implicit=nil,   -- slice implicit elements too (e.g. plots)
		misalign=nil,   -- consider misalignment
		aperture=nil,   -- default aperture
		fringe=nil,     -- enable fringe fields (see element.flags.fringe)
		frngmax=nil,    -- maximum multipole fringe field
		radiate=nil,    -- radiate at slices (always 'damping')
		nocavity=nil,   -- disable rfcavities
		totalpath=nil,  -- variable 't' is the totalpath
		cmap=nil,       -- use the compiled maps when available
		save=false,     -- create mtable and save results
		aper=nil,       -- check aperture (or slice selector name)
		observe=nil,    -- save only in observed elements (every n turns)
		savemap=nil,    -- save damap in the column __map
		atentry=nil,    -- action called when entering an element
		atslice=nil,    -- action called after each element slices
		atexit=nil,     -- action called when exiting an element
		ataper=nil,     -- action called when checking for aperture
		atsave=nil,     -- action called when saving in mtable
		atdebug=nil,    -- action called when debugging the element maps
		savesel=nil,    -- save selector (predicate)
		apersel=nil,    -- aperture selector (predicate)
		coitr=25,       -- maximum number of iterations
		cotol=1e-8,     -- closed orbit tolerance (i.e. max |dX|)
		copred=false,   -- stop on the predicted step (damaps)
		costp=1e-8,     -- relative finite differences step for jacobian
		O1=0,           -- optional final coordinates translation
		info=nil,       -- information level (output on terminal)
		debug=nil,      -- debug information level (output on terminal)
		usrdef=nil,     -- user defined data attached to the mflow
		mflow=nil,      -- mflow, exclusive with other attributes
	}

The :var:`cofind` command format is summarized in :numref:`fig-cofind-synop`, including the default setup of the attributes. Most of these attributes are set to :const:`nil` by default, meaning that :var:`cofind` relies on the :var:`track` command defaults, and their full description is given in the :doc:`track <mad_cmd_track>` command. The other attributes of :var:`track` not listed here (e.g. :literal:`reserve`) are also accepted and passed to :var:`track`, as is :literal:`taper` with the following meaning: with :literal:`taper=true` and radiation, the closed orbit and the :literal:`ktap` of the elements are converged together, i.e. :literal:`ktap` is updated at each iteration and the search ends when both the orbit step and the largest change of :literal:`ktap` are below :literal:`cotol`, see :doc:`taper <mad_cmd_taper>` for the energy of the tapered orbit. A *number* :literal:`n` updates :literal:`ktap` during the :literal:`n` first iterations only.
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
	A *mappable* (or a list of *mappable*) specifying initial coordinates :literal:`{x,px,y,py, t,pt}`, damap, or beta block for each tracked object, i.e. particle or damap. The beta blocks are converted to damaps, while the coordinates are converted to damaps only if :literal:`mapdef` is specified, but both will use :literal:`mapdef` to setup the damap constructor. Each tracked object may also contain a :var:`beam` to override the reference beam, a *logical* :literal:`nosave` to discard this object from being saved in the mtable, and its own :literal:`O1` and :literal:`rfdf` (see :literal:`O1`). Each object is a guess of a closed orbit to search. (default: :const:`nil`, i.e. the origin). 

	Example: :expr:`X0 = { x=1e-3, px=-1e-5 }`.

**O0**
	A *mappable* specifying initial coordinates :literal:`{x,px,y,py,t,pt}` of the reference orbit around which X0 definitions take place. If it has the attribute :expr:`cofind == true`, it will be used as an initial guess to search for the reference closed orbit. (default: :const:`0` ). 

	Example: :expr:`O0 = { x=1e-4, px=-2e-5, y=-2e-4, py=1e-5 }`.

**deltap**
	A *number* (or an *iterable* of *number*) specifying the initial :math:`\delta_p` to convert (using the beam) and add to the :literal:`pt` of each tracked particle or damap, i.e. one closed orbit is searched per :math:`\delta_p` and per object of :literal:`X0`. (default: :const:`nil`). 

	Example: :expr:`deltap = {-1e-3, 0, 1e-3}`.

**nturn**
	A *number* specifying the number of turns to track. (default: :const:`nil`). 

	Example: :expr:`nturn = 2`.

**nslice**
	A *number* specifying the number of slices or an *iterable* of length weights or a *callable* :literal:`(elm, mflw, lw)` returning one of the two previous forms, see :doc:`Integrators <mad_phy_integrators>`. The arguments of the callable are in order, the current element, the tracked map flow, and the length weight of the step. This attribute can be locally overridden by the element. (default: :const:`nil`). 

	Example: :expr:`nslice = 5`.

**mapdef**
	A *logical*, a *number* or a *damap* specification as defined by the :doc:`DAmap <mad_mod_diffmap>` module to track DA maps instead of particles coordinates, see :doc:`track <mad_cmd_track>`. A value of :const:`true` is equivalent to :expr:`{xy=1}`, and the damaps are always truncated to the first order during the search. A value of :const:`false` disables the use of damaps and forces :var:`cofind` to replace each particle by seven particles (the particle and six shifted copies) to approximate its Jacobian by finite differences. (default: :const:`true`). 

	Example: :expr:`mapdef = { xy=3, pt=2 }`.

**method**
	A *number* specifying the order of integration from 1 to 8, or a *string* specifying a special method of integration, see :doc:`Integrators <mad_phy_integrators>`. (default: :const:`nil`). 

	Example: :expr:`method = 'teapot2'`.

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
	A *logical* indicating that fringe fields must be considered or a *number* specifying a bit mask to apply to all elements fringe flags defined by the element module. The value :const:`true` is equivalent to the bit mask :const:`-1`, i.e. allow all the fringe fields enabled by the elements. (default: :const:`nil`). 

	Example: :expr:`fringe = false`.

**secnmul**
	A *number* specifying the number of degrees of the curved multipole fields of the bending elements, see :doc:`track <mad_cmd_track>`. (default: :const:`nil`).

**frngmax**
	A *number* specifying the maximum multipole order of the fringe fields, see :doc:`track <mad_cmd_track>`. (default: :const:`nil`).

**nocavity**
	A *logical* disabling the RF cavities, i.e. enforcing the 4D (5D) closed orbit and optics. (default: :const:`nil`).

	Example: :expr:`nocavity = true`.

**cmap**
	A *logical* enabling the use of the compiled maps when they are available, see :doc:`track <mad_cmd_track>`. (default: :const:`nil`).

**aperture**
	A *mappable* specifying the default aperture of the elements without aperture, see :doc:`track <mad_cmd_track>`. (default: :const:`nil`).

**aper**
	A *logical* or the name of a slice selector enabling the checks of the aperture, see :doc:`track <mad_cmd_track>` and the :ref:`slice selectors <sec.track.slcsel>`. (default: :const:`nil`).

**radiate**
	A *logical* enabling or disabling the radiation. Any value considered as true (e.g. :const:`true`, :literal:`'quantum'` or :literal:`'photon'`) is converted to :const:`true`, i.e. the :literal:`'damping'` radiation, as the closed orbit is defined with the average energy loss only. (default: :const:`nil`). 

	Example: :expr:`radiate = 'average'`.

**totalpath**
	A *logical* indicating to use the totalpath for the fifth variable :literal:`'t'` instead of the local path, i.e. :math:`t=-cT` with :math:`T` the total time of flight (:math:`-s/\beta` for the reference particle), while the local path is :math:`t=s/\beta_0-cT`. (default: :const:`nil`). 

	Example: :expr:`totalpath = true`.

**save**
	A *logical* specifying to create a *mtable* and record tracking information at the observation points. The :literal:`save` attribute can also be a *string* naming a :ref:`slice selector <sec.track.slcsel>`. (default: :const:`false`, i.e. no *mtable*). 

	Example: :expr:`save = true`.

**observe**
	A *number* specifying the observation points to consider for recording the tracking information. A zero value will consider all elements, while a positive value will consider selected elements only, checked with method :meth:`:is_observed`, every :literal:`observe`\ :math:`>0` turns. (default: :const:`nil`). 

	Example: :expr:`observe = 1`.

**savesel**
	A *callable* :literal:`(elm, mflw, lw, islc)` selecting the steps where to save in the mtable, replacing the slice selector given by :literal:`save`, see :ref:`slice selectors <sec.track.slcsel>`. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. The predicate is also called once without element (:literal:`elm=nil`) and with each kind of slice index to determine the steps to consider, hence it must handle :literal:`elm=nil`. (default: :const:`nil`) 

	Example: :expr:`savesel = \\e,_,_,i -> i == -2 and (not e or mylist[e.name] ~= nil)`, i.e. at exit of the elements of :literal:`mylist`.

**savemap**
	A *logical* indicating to save the damap in the column :literal:`__map` of the *mtable*. (default: :const:`nil`). 

	Example: :expr:`savemap = true`.

**atentry**
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at the entry of the elements, before and after the entry patches. The arguments are in order, the current element, the tracked map flow, the direction :literal:`lw` (:math:`\pm 1`) and the slice index :literal:`islc`, i.e. :literal:`-1` before the entry patches and :literal:`-3` after them (only :literal:`-1` for the patches, and never called for the markers). (default: :const:`nil`). 

	Example: :expr:`atentry = myaction`.

**atslice**
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element slice. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :const:`nil`). 

	Example: :expr:`atslice = myaction`.

**atexit** 
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at the exit of the elements, before and after the exit patches. The arguments are in order, the current element, the tracked map flow, the opposite direction :literal:`lw` (:math:`\mp 1`) and the slice index :literal:`islc`, i.e. :literal:`-4` before the exit patches and :literal:`-2` after them (only :literal:`-2` for the patches and the markers, see :ref:`slice selectors <sec.track.slcsel>`). (default: :const:`nil`). 

	Example: :expr:`atexit = myaction`.

**ataper**
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element aperture checks, by default at the end of the body (slice index :const:`-4`). The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. If a particle or a damap hits the aperture, then its :expr:`status="lost"` and it is removed from the list of tracked items. (default: :const:`nil`). 

	Example: :expr:`ataper = myaction`.

**atsave**
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element saving steps, by default at exit. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :const:`nil`). 

	Example: :expr:`atsave = myaction`.

**atdebug**
	A *callable* :literal:`(elm, mflw, lw, [msg], [...])` invoked at the entry and exit of element maps during the integration steps, i.e. within the slices. The arguments are in order, the current element, the tracked map flow, the length weight of the integration step and a *string* specifying a debugging message, e.g. :literal:`"map_name:0"` for entry and :literal:`":1"` for exit. If the level :literal:`debug` :math:`\geq 4` and :literal:`atdebug` is not specified, the default *function* :literal:`mdump` is used. In some cases, extra arguments could be passed to the method. (default: :const:`nil`). 

	Example: :expr:`atdebug = myaction`.

**costp**
	A *number* specifying the relative finite difference step to approximate the Jacobian when damaps are disabled (:literal:`mapdef=false`), i.e. the step is :literal:`costp` times the norm of the coordinates of the current orbit, or :literal:`max(costp, cotol)` for null coordinates. (default: :const:`1e-8`). 

	Example: :expr:`costp = 1e-10`.

**coitr**
	A *number* specifying the maximum number of iterations. If this threshold is reached, all the remaining tracked objects are tagged as :literal:`"unstable"` and a warning is emitted. (default: :const:`25`). 

	Example: :expr:`coitr = 5`.

**cotol**
	A *number* specifying the closed orbit tolerance. If all the coordinates of the Newton step of a particle or a damap are smaller than :literal:`cotol` in absolute value, then it is tagged as :literal:`"stable"` (the last step is applied). If the Jacobian :math:`R-I` is singular, the object is tagged as :literal:`"stable"` if the residual :math:`X_1-X_0` is smaller than :literal:`cotol`, otherwise as :literal:`"singular"` with a warning. (default: :const:`1e-8`). 

	Example: :expr:`cotol = 1e-6`.

**copred**
	A *number* stopping the search of a damap as soon as its next Newton step is predicted below :literal:`copred`, without the pass that would measure and apply this step, or :const:`false` to disable the prediction. The prediction is :math:`c\,d^2`, where :math:`d` is the largest coordinate of the last step in absolute value and :math:`c` the largest of the two estimates :math:`|dx|/|dx_p|^2` given by the last three steps (Newton converges quadratically), hence the search never stops on a prediction before the third pass. The orbit is then at the predicted step of the fixed point, i.e. not closed to :literal:`cotol` by a measured step, and the damap is marked with the field :literal:`copred=true`, which the caller must check, as :var:`twiss` does with its one-turn maps. The finite differences Jacobian (:literal:`mapdef=false`) is not concerned. (default: :const:`false`).

	Example: :expr:`copred = 1e-12`.

**O1**
	A *mappable* specifying the coordinates :literal:`{x,px,y,py,t,pt}` to *subtract* from the final coordinates of the particles or the damaps, i.e. a translation forced at the end of the tracking before the closure, the orbit found satisfies :math:`X_1 = X_0 + O_1`. It allows e.g. to turn a linac into a ring. Each tracked object can hold its own :literal:`O1` and :literal:`rfdf`: with :literal:`rfdf` :math:`=e`, the orbit is the fixed point of the ring with all the RF frequencies scaled by :math:`1+e`, i.e. :literal:`t` is shifted per turn by :math:`\text{sdir}\,l/\beta\,e/(1+e)` with the relative time (:literal:`totalpath=false`), or closed modulo the RF period scaled by :math:`1/(1+e)` with the total path. (default: :const:`0`). 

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
	A *mflow* containing the current state of a :var:`cofind` command. If a map flow is provided, all attributes are discarded except :literal:`nstep`, :literal:`info` and :literal:`debug`, as the command was already set up upon its creation. (default: :const:`nil`). 

	Example: :expr:`mflow = mflow0`.

The search is done in 6D (:math:`x, p_x, y, p_y, t, p_t`) if the final :math:`p_t` of the one-turn map depends on the initial coordinates, i.e. its row of the Jacobian differs from the identity, e.g. with RF cavities, and in 4D (:math:`x, p_x, y, p_y`, with :math:`t` and :math:`p_t` unchanged) otherwise. With :literal:`totalpath=true` in 6D, the accepted time translation must be a common multiple of all active RF periods. If the numerical orbit converges modulo the lowest RF frequency but another RF phase fails to close, the orbit is tagged :literal:`"unstable"` with a warning. The :var:`cofind` command stops when all particles or damaps are tagged as :literal:`"stable"`, :literal:`"unstable"` (with a warning after :literal:`coitr` iterations), :literal:`"singular"` or :literal:`"lost"` (with a warning). The :var:`cofind` command returns the following objects in this order:

**mtbl**
	A *mtable* (only if :literal:`save` is set, :const:`nil` otherwise) corresponding to the TFS table of the :var:`track` command where the :literal:`status` column may also contain the new values :literal:`"stable"`, :literal:`"unstable"` or :literal:`"singular"`.

**mflw**
	A *mflow* corresponding to the map flow of the :var:`track` command. The particles or damaps :literal:`status` are tagged and ordered by :literal:`"stable"`, :literal:`"unstable"`, :literal:`"singular"`, :literal:`"lost"` and :literal:`id`. Each object also receives the attributes :literal:`coitr` (the number of iterations) and, if :literal:`"stable"` or :literal:`"singular"`, :literal:`rank` (the rank of the Jacobian).

Cofind mtable
-------------
.. _sec.cofind.mtable:

The :var:`cofind` command returns the :var:`track` *mtable* unmodified except for the :literal:`status` column. The tracked objects id will appear once per iteration at the :literal:`$end` marker, and other defined observation points if any, until they are removed from the list of tracked objects.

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
    printf("%s %.4e %.4e %d\n", m.status, m.x:get0(), m.px:get0(), m.coitr)
                                          -- stable 7.5523e-04 7.8578e-05 2

    -- same search with finite differences (7 particles)
    local _, mflw = cofind { sequence=seq, mapdef=false }
    printf("%s %.4e %.4e\n", mflw[1].status, mflw[1].x, mflw[1].px)
                                          -- stable 7.5523e-04 7.8578e-05

.. [#f1] Initial coordinates :var:`X0` may override it by providing a beam per particle or damap. 
.. [#f2] The maps and the schemes used by each kind of element are described in the chapter :doc:`Integrators <mad_phy_integrators>`.
