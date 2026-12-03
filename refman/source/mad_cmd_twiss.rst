Twiss
=====
.. _ch.cmd.twiss:

The :var:`twiss` command provides a simple interface to compute the optical functions around an orbit on top of the :var:`track` command, and the :var:`cofind` command if the search for closed orbits is requested.

Command synopsis
----------------
.. _sec.twiss.synop:

The :var:`twiss` command format is summarized in :numref:`fig-twiss-synop`, including the default setup of the attributes. Most of these attributes are set to :const:`nil` by default, meaning that :var:`twiss` relies on the :var:`track` and the :var:`cofind` commands defaults, and their full description is given in these commands. The attribute :literal:`taper` applies to the search of the closed orbits by :doc:`cofind <mad_cmd_cofind>`, while the :literal:`ktap` of the elements are used but not updated by the tracking of the one-turn maps and of the optics.

The :var:`twiss` command proceeds in four phases: the search of the closed orbits with :var:`cofind` for the objects that are not normalizing damaps, the tracking of the one-turn maps around the closed orbits, the computation of their normal forms, and the tracking of the normalizing maps to compute the optical functions saved in the *mtable*. If the longitudinal plane is unstable, a warning is emitted and the command restarts in 4D with :literal:`nocavity=true`. If no normal form can be computed (e.g. all the objects are unstable, singular or lost, or a transverse plane is unstable), a warning is emitted and the command returns :const:`nil` and the *mflow*. A transverse plane is unstable if its eigenvalues are hyperbolic (moduli differ), or, without radiation (symplectic one-turn map), if their modulus exceeds 1, e.g. for a coupled instability at a sum resonance. With radiation, the damped or anti-damped planes keep their tunes (e.g. :literal:`dir=-1`, or :math:`J_x<0`), and a coupled instability is only reported by the warning :literal:`unstable motion`, as its eigenvalues cannot be distinguished from those of an anti-damped plane without an arbitrary threshold.

.. code-block:: lua
	:name: fig-twiss-synop
	:caption: Synopsis of the :var:`twiss` command with default setup.


	mtbl, mflw [, eidx] = twiss {
		sequence=sequ,  -- sequence (required)
		beam=nil,       -- beam (or sequence.beam, required)
		range=nil,      -- range of tracking (or sequence.range)
		dir=nil,        -- s-direction of tracking (1 or -1)
		s0=nil,         -- initial s-position offset [m]
		X0=nil,         -- initial coordinates (or damap(s), or beta block(s))
		O0=nil,         -- initial coordinates of reference orbit
		deltap=nil,     -- initial deltap(s)
		chrom=false,    -- "5D" (true or dp): chromatic functions, "56D", "6D": 6D dq
		coupling=false, -- compute optical functions for non-diagonal modes
		radint=false,   -- synchrotron radiation integrals and partition numbers
		trkopt=false,   -- list of parametric optical functions to track
		trkrdt=false,   -- list of RDTs to track (names starting by 'f' or 'h')
		beamsize=false, -- compute rms beam sizes from the emittances
		dpder=false,    -- derivatives with respect to delta instead of pt
		nturn=nil,      -- number of turns to track
		nstep=nil,      -- number of elements to track (last phase)
		nslice=nil,     -- number of slices (or weights) for each element
		method=nil,     -- method or order for integration (1 to 8)
		model=nil,      -- model for integration ('DKD' or 'TKT')
		mapdef=2,       -- setup for damap (true => {xy=1}, number => {xy=n})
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
		save=true,      -- create mtable and save results
		aper=nil,       -- check aperture (or slice selector name)
		observe=0,      -- save only in observed elements (every n turns)
		savemap=nil,    -- save damap in the column __map
		saveanf=nil,    -- save the analysed normal forms in the column __nf
		atentry=nil,    -- action called when entering an element
		atslice=nil,    -- action called after each element slices
		atexit=nil,     -- action called when exiting an element
		ataper=nil,     -- action called when checking for aperture
		atsave=nil,     -- action called when saving in mtable
		atdebug=nil,    -- action called when debugging the element maps
		savesel=nil,    -- save selector (predicate)
		apersel=nil,    -- aperture selector (predicate)
		coitr=nil,      -- maximum number of iterations
		cotol=nil,      -- closed orbit tolerance (i.e. max |dX|)
		costp=nil,      -- relative finite differences step for jacobian
		O1=nil,         -- optional final coordinates translation
		info=nil,       -- information level (output on terminal)
		debug=nil,      -- debug information level (output on terminal)
		usrdef=nil,     -- user defined data attached to the mflow
		mflow=nil,      -- mflow, exclusive with other attributes except nstep
	}

The :var:`twiss` command supports the following attributes:

.. _twiss.attr:

**sequence**
	The *sequence* to track. (no default, required). 

	Example: :expr:`sequence = lhcb1`.

**beam**
	The reference *beam* for the tracking. If no beam is provided, the command looks for a beam attached to the sequence, i.e. the attribute :literal:`seq.beam`. [#f1]_ (default: :const:`nil`).

	Example: :expr:`beam = beam 'lhcbeam' { beam-attributes }`.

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
	A *mappable* (or a list of *mappable*) specifying initial coordinates :literal:`{x,px,y,py, t,pt}`, damap, or beta0 block for each tracked object, i.e. particle or damap. The beta0 blocks and the coordinates are converted to damaps with :literal:`mapdef`, as :var:`twiss` always uses damaps. A closed orbit is searched for each object that is not a normalizing damap (beta block or normal form, status :literal:`"Aset"`), unless the object has the attribute :expr:`cofind=false`. Each tracked object may also contain a :var:`beam` to override the reference beam, a *logical* :literal:`nosave` to discard this object from being saved in the mtable, and its own :literal:`O1` and :literal:`rfdf` (see :var:`cofind`). (default: :const:`nil`, i.e. the origin). 

	Example: :expr:`X0 = { x=1e-3, px=-1e-5 }`.

**O0** 
	A *mappable* specifying initial coordinates :literal:`{x,px,y,py,t,pt}` of the reference orbit around which X0 definitions take place. If it has the attribute :literal:`cofind == true` (or :expr:`O0 = true` for the origin), it will be used as an initial guess to search for the reference closed orbit. (default: :const:`0`). 

	Example: :expr:`O0 = { x=1e-4, px=-2e-5, y=-2e-4, py=1e-5 }`.

**deltap**
	A *number* (or an *iterable* of *number*) specifying the initial :math:`\delta_p` to convert (using the beam) and add to the :literal:`pt` of each tracked particle or damap, i.e. one set of optical functions is computed per :math:`\delta_p` and per object of :literal:`X0`. (default: :const:`nil`). 

	Example: :expr:`deltap = {-1e-3, 0, 1e-3}`.

**chrom**
	A *logical*, a *number* or a *string* specifying the chromatic analysis (:const:`nil` is converted to :const:`false`):

	- :literal:`"5D"` (or :const:`true`, or a number :math:`\delta_p`) adds a second set of deltaps shifted by :const:`1e-6` (or :math:`\delta_p`) to compute by finite difference the chromatic functions (see the columns added below), for verification and debugging. These extra rows are not saved. The differences are normalized by the actual :math:`p_t` interval of each pair, i.e. all the chromatic derivatives are with respect to :math:`p_t`. The chromaticities :literal:`dq1`, :literal:`dq2`, :literal:`dq3` come then from these finite differences of the tunes. Without :literal:`"5D"`, they come from the normal form for :literal:`mapdef` of order :math:`\geq 2` (default), and are :const:`0` for order 1. The :literal:`"5D"` analysis needs :literal:`save=true`, and with cavities (6D) a warning is emitted as the shifted orbits close at the RF fixed point, i.e. it needs :literal:`nocavity=true`.
	- :literal:`"56D"` adds no deltap. With cavities (6D), :literal:`dq1` and :literal:`dq2` are those of the one-turn map without cavities and radiation around the 6D closed orbit, equal to the 5D chromaticities when :math:`p_t` is closed; without :literal:`"56D"` or :literal:`"6D"` they are :const:`0` in 6D. Without cavities, :literal:`"56D"` gives the chromaticities of the normal form as :const:`false` does.
	- :literal:`"6D"` needs a 6D map with RF (else a warning is emitted and the 5D chromaticities are given). :literal:`dq1` and :literal:`dq2` are the derivatives of the tunes with respect to the RF frequencies, all scaled by :math:`f(1\pm e)`, expressed versus :math:`p_t` of the 6D fixed point by the centred finite difference :math:`dQ/dp_t = (Q(e)-Q(-e))/(p_t(e)-p_t(-e))` with :math:`e = 10^{-6}` times the slip factor. This is the chromaticity measured by an RF frequency shift; it equals the :literal:`"56D"` chromaticity only in the adiabatic limit (small :literal:`q3`). It needs :literal:`mapdef` of order :math:`\geq 2`. The two maps at the shifted frequencies are built at first order in the shift from the order 2 of the one-turn map, hence they are not exactly symplectic: their deviation is printed (e.g. :const:`1.2e-10` for the ring of the :doc:`guide <mad_gen_guide>`) and :func:`normal` symplectifies them before computing their tunes. A warning "6D dq: fixed point at f(1+-e) not reached" is emitted when the last Newton step to the fixed point of a shifted map is larger than :const:`1e-6` times the shift of the fixed point, and :literal:`dq1` and :literal:`dq2` are then inaccurate (one-turn map close to singular, or shift beyond its order 2).

	(default: :const:`false`). 

	Example: :expr:`chrom = true`.

**coupling**
	A *logical* specifying to calculate the optical functions for coupling terms in the normalized forms. (default: :const:`false`). 

	Example: :expr:`coupling = true`.

**radint**
	A *logical* specifying to compute the synchrotron radiation integrals :math:`I_1` to :math:`I_6` and :math:`I_8` from the optics in the bending elements, and the damping partition numbers :math:`J_x` and :math:`J_\epsilon` of the header, independently of :literal:`radiate` and :literal:`chrom`. (default: :const:`false`).

	Example: :expr:`radint = true`.

**trkopt**
	A *list* of *string* specifying the parametric optical functions to save as columns, computed as polynomials of the map and of its parameters (knobs, see :literal:`mapdef` and :doc:`DAmap <mad_mod_diffmap>`). The name is the function (:literal:`alfa`, :literal:`beta`, :literal:`gama`, :literal:`mu`, :literal:`dmu`, :literal:`dx`, :literal:`dpx`, :literal:`dy`, :literal:`dpy`, :literal:`wx`, :literal:`wxp`, :literal:`wy`, :literal:`wyp`, :literal:`alfx`, :literal:`betx`, :literal:`alfy`, :literal:`bety`, :literal:`kpa`, :literal:`ev`, :literal:`f`, :literal:`c`, :literal:`r`, :literal:`disp`) followed by its plane(s), or the orbit (:literal:`x`, :literal:`px`, :literal:`y`, :literal:`py`, :literal:`t`, :literal:`pt`, in the frame of the laboratory as the columns of the orbit), then :literal:`'_'` and the exponents of the parameters (empty for the value), or :literal:`'-'` and the exponents of the variables and parameters, e.g. :literal:`'beta11_'` (value), :literal:`'beta11_1'` (:math:`\partial\beta_{11}/\partial k_1` for the first knob), :literal:`'x_'` (orbit, as the column :literal:`x`), :literal:`'x_01'` (:math:`\partial x/\partial k_2`), :literal:`'px_2'` (:math:`\partial^2 p_x/\partial k_1^2`), :literal:`'mu1-000001'` (:math:`\partial\mu_1/\partial p_t` in 4D and 5D, while in 6D the exponents of the variables are those of the normal coordinates, :literal:`'dmu1_'` giving :math:`\partial\mu_1/\partial p_t`). The coefficients are partial derivatives, i.e. including the factorials of the repeated exponents. The damaps must be of order high enough: the first derivatives of the linear optics with respect to a knob need the terms in :math:`x\,k`, i.e. :expr:`mo=2`, :expr:`po=1` and :expr:`to=2` (the default :expr:`to=3` adds :math:`x^2k` and :math:`k^2`, inexact if the knob moves the closed orbit). The orders :expr:`mo=1` and :expr:`po=1` are enough only if the knobs do not move the closed orbit (e.g. quadrupole knobs on a zero orbit); otherwise (e.g. kickers, feed-down) the terms in :math:`x\,k` are wrong and :func:`twiss` warns that the closed orbit depends on the parameters (see :doc:`DAmap <mad_mod_diffmap>`). The closed orbit and its first derivatives with respect to all the knobs (e.g. kickers) only need :expr:`mo=1`, :expr:`po=1` and :expr:`to=1`, together with the linear optics without parameters. A total order :var:`to` too low for a name is an error, e.g. :literal:`'beta11_1'` needs :expr:`to>=2` and :literal:`'dmu1_1'` :expr:`to>=3`. (default: :const:`false`). 

	Example: :expr:`trkopt = {'beta11_', 'beta11_1', 'mu1_1'}`.

**trkrdt**
	A *list* of *string* specifying the resonance driving terms to save as columns (*complex*), computed from the normal form analysis at each saved row, named :literal:`'f'` (generating function) or :literal:`'h'` (Hamiltonian terms) followed by the exponents :literal:`jklm` (4D) or :literal:`jklmnp` (6D) of the generating function, e.g. :literal:`'f3000'`, :literal:`'f2100'`, :literal:`'f4000'`. A non-resonant name (same exponents in each plane) emits a warning, as the term is zero by construction. These are nonlinear terms of total degree :math:`\geq 3`, the linear coupling RDTs :literal:`f1001` and :literal:`f1010` are obtained with :literal:`coupling=true`. Another name raises an error. The damaps must be of order :math:`\geq` the total degree of the requested RDTs (an error is raised otherwise, e.g. for :literal:`'f3000'` with :expr:`mapdef=2`), e.g. :expr:`X0 = damap {nv=6, mo=4}` for RDTs up to order 4, or with orders per variable to reduce the cost, e.g. :expr:`X0 = damap {nv=6, no={4,4,4,4,1,1}}` for the transverse RDTs with the linear dependence on :math:`t, p_t`. With :literal:`observe=1`, only the observed elements (by default :literal:`$end`) are analysed, much faster for an optimization of the RDTs at one location. (default: :const:`false`). 

	Example: :expr:`trkrdt = {'f3000', 'f2100', 'f1020', 'f4000'}`.

**beamsize**
	A *logical* specifying to calculate the rms beam sizes from the emittances :literal:`ex`, :literal:`ey`, :literal:`et` of the header. (default: :const:`false`). 

	Example: :expr:`beamsize = true`.

**dpder**
	A *logical* specifying to convert the *mtable* to derivatives with respect to :math:`\delta = \Delta P/P_0` instead of :math:`p_t`, see :func:`tw2dp` of :doc:`gphys <mad_mod_gphys>`. It cannot be used with :literal:`trkrdt`, :literal:`saveanf` or :literal:`savemap`. (default: :const:`false`). 

	Example: :expr:`dpder = true`.

**saveanf**
	A *logical* specifying to save the analysed normal forms in the column :literal:`__nf`, e.g. to compute other RDTs afterwards with :literal:`mtbl.__nf[i]:gnfu'0040'`. As for :literal:`trkrdt`, the damaps must be of order :math:`\geq 2` (an error is raised otherwise, e.g. for :expr:`mapdef=1`). (default: :const:`nil`). 

	Example: :expr:`saveanf = true`.

**nturn**
	A *number* specifying the number of turns to track. (default: :const:`nil`). 

	Example: :expr:`nturn = 2`.

**nstep**
	A *number* specifying the number of elements to track during the last phase, i.e. the tracking of the optical functions, see :var:`track`. The tunes, chromaticities and other summary fields of the header are computed only when the whole range is tracked. (default: :const:`nil`). 

	Example: :expr:`nstep = 1`.

**nslice**
	A *number* specifying the number of slices or an *iterable* of length weights or a *callable* :literal:`(elm, mflw, lw)` returning one of the two previous forms, see :doc:`Integrators <mad_phy_integrators>`. The arguments of the callable are in order, the current element, the tracked map flow, and the length weight of the step. This attribute can be locally overridden by the element. (default: :const:`nil`). 

	Example: :expr:`nslice = 5`.

**mapdef** 
	A *logical*, a *number* or a *damap* specification as defined by the :doc:`DAmap <mad_mod_diffmap>` module for the damaps tracked by :var:`twiss`, which always uses damaps. A *number* :math:`n` is equivalent to :literal:`{xy=n}` and :const:`true` to :literal:`{xy=1}`, while the value :const:`false` raises an error. The default order 2 gives the chromaticities from the normal form. (default: :const:`2`). 

	Example: :expr:`mapdef = { xy=3, pt=2 }`.

**method**
	A *number* specifying the order of integration from 1 to 8, or a *string* specifying a special method of integration, see :doc:`Integrators <mad_phy_integrators>`. (default: :const:`nil`). 

	Example: :expr:`method = 'teapot2'`.

**model**
	A *string* specifying the integration model, either :literal:`'DKD'` for *Drift-Kick-Drift* thin lens integration or :literal:`'TKT'` for *Thick-Kick-Thick* thick lens integration. [#f7]_ (default: :const:`nil`) 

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
	A *logical* enabling or disabling the radiation. Any value considered as true (e.g. :const:`true`, :literal:`'quantum'` or :literal:`'photon'`) is converted to :const:`true`, i.e. the :literal:`'damping'` radiation, for all the phases of :var:`twiss`. With radiation, the header fields :literal:`ex`, :literal:`ey`, :literal:`et` are the equilibrium emittances, see :doc:`Emittances <mad_cmd_emit>`. (default: :const:`nil`). 

	Example: :expr:`radiate = true`.

**totalpath**
	A *logical* indicating to use the totalpath for the fifth variable :literal:`'t'` instead of the local path, i.e. :math:`t=-cT` with :math:`T` the total time of flight (:math:`-s/\beta` for the reference particle), while the local path is :math:`t=s/\beta_0-cT`. (default: :const:`nil`). 

	Example: :expr:`totalpath = true`.

**save**
	A *logical* specifying to create a *mtable* and record tracking information at the observation points. The :literal:`save` attribute can also be a *string* naming a :ref:`slice selector <sec.track.slcsel>`. (default: :const:`true`). 

	Example: :expr:`save = 'atbound'`.

**observe**
	A *number* specifying the observation points to consider for recording the tracking information. A zero value will consider all elements, while a positive value will consider the observed elements only, checked with method :meth:`:is_observed`, every :literal:`observe`\ :math:`>0` turns. (default: :const:`0`). 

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
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element aperture checks, by default at the end of the body (slice index :const:`-4`). The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. If a particle or a damap hits the aperture, then its :literal:`status="lost"` and it is removed from the list of tracked items. (default: :const:`nil`). 

	Example: :expr:`ataper = myaction`.

**atsave**
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element saving steps, by default at exit. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :const:`nil`). 

	Example: :expr:`atsave = myaction`.

**atdebug**
	A *callable* :literal:`(elm, mflw, lw, [msg], [...])` invoked at the entry and exit of element maps during the integration steps, i.e. within the slices. The arguments are in order, the current element, the tracked map flow, the length weight of the integration step and a *string* specifying a debugging message, e.g. :literal:`"map_name:0"` for entry and :literal:`":1"` for exit. If the level :literal:`debug` :math:`\geq 4` and :literal:`atdebug` is not specified, the default *function* :literal:`mdump` is used. In some cases, extra arguments could be passed to the method. (default: :const:`nil`). 

	Example: :expr:`atdebug = myaction`.

**costp**
	A *number* specifying the relative finite difference step to approximate the Jacobian, see :var:`cofind`. If it is given (:const:`true` for the default :const:`1e-8` of :var:`cofind`), the closed orbits are searched with this Jacobian instead of the damaps, :const:`false` being as :const:`nil`. (default: :const:`nil`, i.e. the damaps). 

	Example: :expr:`costp = 1e-10`.

**coitr**
	A *number* specifying the maximum number of iterations. If this threshold is reached, all the remaining tracked objects are tagged as :literal:`"unstable"` and a warning is emitted, see :var:`cofind`. (default: :const:`nil`, i.e. :const:`25`). 

	Example: :expr:`coitr = 5`.

**cotol**
	A *number* specifying the closed orbit tolerance. If all the coordinates of the Newton step of a particle or a damap are smaller than :literal:`cotol` in absolute value, then it is tagged as :literal:`"stable"`, see :var:`cofind`. (default: :const:`nil`, i.e. :const:`1e-8`). 

	With damaps, :var:`twiss` calls :var:`cofind` with :expr:`copred = min(1e-12, cotol)`: the search stops when the next Newton step is predicted below this bound, and the one-turn map, tracked from this orbit at the order of :var:`twiss`, measures this step. If the measured step is above :math:`\max(\min(10^{-12}, \text{cotol}), \varepsilon l)`, with :math:`\varepsilon l` the rounding level of the orbit over the length :math:`l` of the sequence (:math:`\varepsilon = 2.2\times 10^{-16}`, i.e. :math:`2.2\times 10^{-14}` for 100 m and :math:`5.9\times 10^{-12}` for the LHC), the orbit is searched again with measured steps and the one-turn map is tracked again (message "orbit(s) not closed by the one-turn-map(s)" with :literal:`info>=2`). The orbit reported is thus within this bound of the fixed point, not closed by a last measured step. E.g. on a ring of 10 FODO cells and 100 m (quadrupoles and sextupoles of 0.5 m, :math:`k_1=\pm 0.6`, :math:`k_2=1` and :math:`-1.5`, bends of 3 m, kicks of 0.3 and :math:`-0.5` mrad at 40.6 and 70.6 m, protons of 450 GeV, :math:`x=3.4\times 10^{-2}` m at the start for :literal:`deltap=0`, :math:`2.1\times 10^{-2}` m for :literal:`deltap=0.01`), the default needs 5 passes of :var:`cofind` for :literal:`deltap=0` and 4 for :literal:`deltap=0.01`, against 6 and 5 for a measured search of :var:`cofind` with :expr:`cotol=1e-14`, its residual :math:`|\mathcal{M}(z_0)-z_0|` on :math:`x` and :math:`p_x` is at most :math:`5.0\times 10^{-16}` and :math:`5.1\times 10^{-15}` respectively, and its :math:`x` differs from the one of the finite differences search (:literal:`costp`) by :math:`2.0\times 10^{-15}` and :math:`1.4\times 10^{-15}` m. A smaller :literal:`cotol` tightens the bound down to :math:`\varepsilon l`: on this ring, the orbit of :expr:`cotol=1e-14` is the default one.

	Example: :expr:`cotol = 1e-6`.

**O1**
	A *mappable* specifying the coordinates :literal:`{x,px,y,py,t,pt}` to *subtract* from the final coordinates of the particles or the damaps during the closed orbit search, see :var:`cofind`. (default: :const:`nil`, i.e. :const:`0`). 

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
	A *mflow* containing the current state of a :var:`twiss` command. If a map flow is provided, all attributes are discarded except :literal:`nstep`, :literal:`info` and :literal:`debug`, as the command was already set up upon its creation. (default: :const:`nil`). 

	Example: :expr:`mflow = mflow0`.


The :var:`twiss` command returns the following objects in this order:

**mtbl** 
	A *mtable* corresponding to the augmented TFS table of the :var:`track` command with the :var:`twiss` command columns, or :const:`nil` if the command could not be completed or :literal:`save=false`.

**mflw** 
	A *mflow* corresponding to the augmented map flow of the :var:`track` command with the :var:`twiss` command data.

**eidx**
	An optional *number* corresponding to the index of the last tracked element in the sequence when :literal:`nstep` stopped the last phase before the end of the :literal:`range`. (:const:`nil` otherwise).

Twiss mtable
------------
.. _sec.twiss.mtable:

The :var:`twiss` command returns a *mtable* where the information described hereafter is the default list of fields written to the TFS files. [#f2]_ 

The header of the *mtable* contains the fields of the :ref:`track mtable <sec.track.mtable>` (from :literal:`name` to :literal:`lost`, except that :literal:`type` is :literal:`"twiss"`), followed by the fields in the default order: [#f3]_

**chrom**
	The value of the command attribute :literal:`chrom`, i.e. :const:`false`, :literal:`"5D"`, :literal:`"56D"` or :literal:`"6D"`.
**coupling**
	The value of the command attribute :literal:`coupling`.
**radint**
	The value of the command attribute :literal:`radint`.
**trkopt**
	The value of the command attribute :literal:`trkopt`.
**trkrdt**
	The value of the command attribute :literal:`trkrdt`.
**length**
	The :math:`s`-length of the tracked design orbit [m].
**q1**, **q2**, **q3**
	The tunes of the modes 1, 2 and 3, i.e. the total phase advances in units of :math:`2\pi`. The sign of the tune of mode 3 follows PTC: positive above the transition energy, negative below. They are :const:`0` for a mode that does not exist or is unstable.
**dq1**, **dq2**, **dq3**
	The chromaticities of the modes 1, 2 and 3, i.e. the derivatives of the tunes with respect to :math:`p_t` (:math:`\delta` with :literal:`dpder`), see the attribute :literal:`chrom`. They are :const:`0` if the tune is :const:`0` or if they are below :literal:`MAD.gphys.tol.ofun_tol`.
**alfap**
	The momentum compaction factor of the closed orbit

	.. math::

	   \alpha_p = \frac{p}{C}\frac{dC}{dp} = 1/\gamma^2 + \eta_p,

	with :math:`\gamma` of the closed orbit.
**etap**
	The phase slip factor

	.. math::

	   \eta_p = -(1+\delta)\beta^2 R_{56}/C,

	with :math:`R_{56} = \partial t/\partial p_t` of the one-turn map (without the cavities), :math:`\beta` and :math:`\delta` of the closed orbit, and :math:`C = \beta(L/\beta_0 - \Delta t)` its path length, :math:`L` the length and :math:`\Delta t` the change of :math:`t` over the turn. With :literal:`deltap=0`, :math:`\eta_p = -R_{56}\beta_0^2/L`.
**gammatr**
	The gamma of transition

	.. math::

	   \gamma_{\text{tr}} = \text{sign}(\alpha_p)/\sqrt{|\alpha_p|},

	i.e. negative for a negative momentum compaction.
**synch_1**, ..., **synch_6**, **synch_8**
	The synchrotron radiation integrals :math:`I_1` to :math:`I_6` and :math:`I_8`, computed from the optics with :literal:`radint=true`, :const:`0` otherwise.
**jx**
	The horizontal damping partition number :math:`J_x = 1 - I_4/I_2` from the synchrotron radiation integrals (Sands), :const:`0` without bends or without :literal:`radint=true`.
**je**
	The longitudinal damping partition number :math:`J_\epsilon = 2 + I_4/I_2` from the synchrotron radiation integrals (Sands), :const:`0` without bends or without :literal:`radint=true`.
**ex**, **ey**, **et**
	The emittances of the modes 1, 2 and 3 [m]. With :literal:`radiate`, the equilibrium emittances

	.. math::

	   \epsilon_k = \lambda_k^2\langle\Delta J_k\rangle / (1-\lambda_k^2),

	with :math:`\lambda_k^2` the squared moduli of the eigenvalues of the radiating one-turn map and :math:`\langle\Delta J_k\rangle` the excitation of the invariants of the modes by the variance of the photons energy at each radiation kick of the tracking, :const:`0` for an undamped mode. Otherwise the emittances of the beam.

**dpder**
	:const:`true` if the *mtable* was converted to derivatives with respect to :math:`\delta` (attribute :literal:`dpder` or :func:`tw2dp`), absent otherwise.

The values of the fields from :literal:`q1` to :literal:`et` are lists with one value per tracked object of :literal:`X0` (and :literal:`deltap`), or the value itself if there is only one object. They are computed only when the whole range was tracked, i.e. not when :literal:`nstep` stopped the command before the end.

The core of the *mtable* contains the columns of the :ref:`track mtable <sec.track.mtable>` (from :literal:`name` to :literal:`status`), followed by the columns in the default order: [#f6]_

**alfa11**, **beta11**, **gama11**
	The optical functions :math:`\alpha` [1], :math:`\beta` [m] and :math:`\gamma` [1/m] of the mode 1 in the plane :math:`x` (Mais-Ripken) at the :math:`s`-position, see :doc:`Optics <mad_phy_optics>`.
**mu1**
	The phase advance :math:`\mu` of mode 1 at the :math:`s`-position, in units of :math:`2\pi`.
**dx**, **dpx**
	The dispersion functions of :math:`x` [m] and :math:`p_x` [1] at the :math:`s`-position, i.e. derivatives with respect to :math:`p_t` (:math:`\delta` with :literal:`dpder`).
**alfa22**, **beta22**, **gama22**
	The optical functions :math:`\alpha` [1], :math:`\beta` [m] and :math:`\gamma` [1/m] of the mode 2 in the plane :math:`y` at the :math:`s`-position.
**mu2**
	The phase advance :math:`\mu` of mode 2 at the :math:`s`-position, in units of :math:`2\pi`.
**dy**, **dpy**
	The dispersion functions of :math:`y` [m] and :math:`p_y` [1] at the :math:`s`-position.
**alfa33**, **beta33**, **gama33**
	The optical functions :math:`\alpha`, :math:`\beta` and :math:`\gamma` of the mode 3 in the plane :math:`t` at the :math:`s`-position, :const:`0`, :const:`1`, :const:`1` without longitudinal mode (4D, 5D).
**mu3**
	The phase advance :math:`\mu` of mode 3 at the :math:`s`-position, in units of :math:`2\pi`, signed as the tune :literal:`q3`, :const:`0` without longitudinal mode.
**__map**
	The damap at the :math:`s`-position, only if :literal:`savemap` is set. [#f5]_
**__nf**
	The analysed normal form at the :math:`s`-position, only if :literal:`saveanf` is set. [#f5]_

The :literal:`chrom` attribute (:literal:`"5D"`) adds the following columns to the *mtable* (for the modes 1 and 2 in their planes, the derivatives are with respect to :math:`p_t`):

**dmu1**, **dmu2**, **dmu3**
	The chromatic derivatives of the phase advances of the modes 1, 2 and 3 at the :math:`s`-position, in units of :math:`2\pi`.
**Dx**, **Dpx**, **Dy**, **Dpy**
	The dispersion functions of :math:`x`, :math:`p_x`, :math:`y` and :math:`p_y` at the :math:`s`-position computed by finite difference of the orbits, e.g. :math:`D_x = (x(p_t+\Delta p_t) - x(p_t))/\Delta p_t`, to compare with :literal:`dx`, :literal:`dpx`, :literal:`dy` and :literal:`dpy` computed from the damaps.
**ddx**, **ddpx**, **ddy**, **ddpy**
	The second order dispersions of :math:`x`, :math:`p_x`, :math:`y` and :math:`p_y` at the :math:`s`-position, i.e. half the derivatives of the dispersions, the coefficient of :math:`p_t^2` in :math:`x(p_t) = d_x p_t + dd_x p_t^2`, computed by a forward finite difference of the dispersions with the step of :literal:`chrom` (:math:`\delta = 10^{-6}` by default), hence with the truncation :math:`\frac{3}{2}c\,\Delta p_t` (:math:`c` the coefficient of :math:`p_t^3`) and a cancellation error growing as :math:`1/\Delta p_t`. E.g. against the coefficient of the closed orbits at :math:`p_t = \pm 5\cdot 10^{-4}, \pm 10^{-3}`, :literal:`ddx` agrees to :math:`6.4\cdot 10^{-7}` (relative) in the ring of 20 cells below (tune 4.783, protons of 2 GeV), and to :math:`1.5\cdot 10^{-6}` in the ring of four cells of the example of :doc:`Emittances <mad_cmd_emit>` (tune 1.747, protons of 2 GeV, without cavity), where the steps :math:`10^{-5}` and :math:`10^{-7}` give :math:`1.5\cdot 10^{-5}` and :math:`6.7\cdot 10^{-7}`.
**wx**, **wy**
	The chromatic amplitude functions (Montague) of the modes 1 and 2 at the :math:`s`-position, :math:`W = \sqrt{a^2+b^2}` with :math:`b = (\partial\beta/\partial p_t)/\beta` and :math:`a = \partial\alpha/\partial p_t - \alpha b`.
**wxp**, **wyp**
	The chromatic phase functions of the modes 1 and 2 at the :math:`s`-position, :math:`\text{atan2}(a,b)` in units of :math:`2\pi`, continuous along the sequence.

The :literal:`coupling` attribute adds the following columns to the *mtable*:

**alfa12**, **beta12**, **gama12**, **alfa13**, **beta13**, **gama13**
	The optical functions :math:`\alpha`, :math:`\beta` and :math:`\gamma` of the modes 2 and 3 in the plane :math:`x` (Mais-Ripken, :literal:`betaij` is the function of the mode :math:`j` in the plane :math:`i`) at the :math:`s`-position, see :doc:`Optics <mad_phy_optics>`.
**alfa21**, **beta21**, **gama21**, **alfa23**, **beta23**, **gama23**
	The optical functions of the modes 1 and 3 in the plane :math:`y` at the :math:`s`-position.
**alfa31**, **beta31**, **gama31**, **alfa32**, **beta32**, **gama32**
	The optical functions of the modes 1 and 2 in the plane :math:`t` at the :math:`s`-position. The functions involving the mode or the plane 3 are :const:`0` without longitudinal mode (4D, 5D).
**betx**, **bety**, **alfx**, **alfy**
	The optical functions of the modes in the Edwards-Teng parametrization, i.e. :math:`\beta_{11}(1+\delta)/\kappa`, :math:`\beta_{22}(1+\delta)/\kappa`, :math:`\alpha_{11}/\kappa` and :math:`\alpha_{22}/\kappa`, with :math:`\delta` the relative momentum deviation of the orbit, see :doc:`Optics <mad_phy_optics>`.
**kpa**
	The Edwards-Teng parameter :math:`\kappa = 1-\det C`, :const:`1` without coupling.
**ev1**, **ev2**
	The complex phases :math:`e^{i\nu_1}` and :math:`e^{i\nu_2}` of the eigenvectors of the modes 1 and 2 projected on the other plane, i.e. the phases :math:`\nu_1`, :math:`\nu_2` of the parametrization of Lebedev and Bogacz (:const:`0` when the projection vanishes). Their modulus is :const:`1` (to :math:`4\cdot 10^{-16}`) and they are kept complex to avoid the branch cut of the angles, e.g. :math:`\nu_1` crosses :math:`\pm\pi` three times along the 24 rows of the coupled ring of :doc:`Optics <mad_phy_optics>`. They are needed to rebuild the normalizing map from a coupled :var:`beta0` block, not for :math:`R`, :literal:`f1001` and :literal:`f1010`, computed from :math:`A`.
**r11**, **r12**, **r21**, **r22**
	The elements of the Edwards-Teng coupling matrix :math:`R = -A_{21}A_{11}^{-1}` of the normalizing map.
**f1010**, **f1001**
	The linear coupling resonance driving terms (*complex*), the difference and sum resonances, respectively for :literal:`f1001` and :literal:`f1010`.

The :literal:`beamsize` attribute adds the following columns to the *mtable*, with

.. math::

   \sigma_r^2 = \sum_k \epsilon_k (A_{r,2k-1}^2 + A_{r,2k}^2)

for the normalizing map :math:`A` at the :math:`s`-position, the emittances :math:`\epsilon_k` of the header and, with :literal:`radiate`, the excitation since the start added to compensate the damping of :math:`A`. Without longitudinal mode (4D), the mode 3 is replaced by :math:`\langle t^2\rangle =` :literal:`sigt`:math:`^2` and :math:`\langle p_t^2\rangle = (`:literal:`sige`:math:`/\beta)^2` of the beam:

**sigx**, **sigpx**, **sigy**, **sigpy**, **sigt**, **sigpt**
	The rms beam sizes of :math:`x` [m], :math:`p_x` [1], :math:`y` [m], :math:`p_y` [1], :math:`t` [m] and :math:`p_t` [1] at the :math:`s`-position (:math:`\ell = (t-t_0)\beta` and :math:`\delta` for :literal:`sigt` and :literal:`sigpt` with :literal:`dpder`).

The :literal:`trkopt` and :literal:`trkrdt` attributes add one column per name of their lists.


.. rubric:: Frames of the rows

The rows saved inside the body of an element (e.g. with :expr:`save='atbody'`) give the orbit columns :literal:`x`, :literal:`px`, :literal:`y`, :literal:`py` in the frame of the element, i.e. rolled by its :literal:`tilt` and by the :literal:`dpsi` of its misalignment (or of its assembly), as the tracked coordinates, while the optical functions (Mais-Ripken and Edwards-Teng functions, phase advances, dispersions, coupling) and the columns of :literal:`trkopt`, :literal:`trkrdt` and :literal:`saveanf` are computed from the map rotated back to the frame of the sequence (laboratory frame), i.e. they are continuous through the element. For example, in a drift-like quadrupole of tilt :math:`\pi/2` with the orbit :math:`x=10^{-3}`, the row of the body has :math:`x=0`, :math:`y=-10^{-3}`, and the same :literal:`beta11`, :literal:`beta22` and :literal:`dx` as without tilt.

.. rubric:: Exchange of the planes (mode flip)

When the coupling is so strong that the modes exchange their planes (frame rotator :literal:`srotation` of 90 degrees, skew quadrupoles), the phase advances :literal:`mu1`, :literal:`mu2` and the coupled functions (:literal:`betx`, :literal:`bety`, :literal:`alfx`, :literal:`alfy`, :literal:`kpa`, :literal:`ev1`, :literal:`ev2`, :literal:`r11` to :literal:`r22`, :literal:`f1001`, :literal:`f1010`) follow the modes in the way of the *mode flip* of MAD-X: they are read in the planes rotated by a quarter of turn, :math:`(x,y) \to (y,-x)`, as soon as :math:`\kappa = 1-\det C` of Edwards-Teng is below 0.1. The same holds for the functions and the RDTs of the damaps (:literal:`trkopt`, :literal:`trkrdt`, :literal:`saveanf`). The Mais-Ripken functions (:literal:`beta11`, :literal:`beta12`, ...) and the orbit are always the ones of the planes :math:`x` and :math:`y` of the frame of the beam.

Tracking linear normal form
---------------------------

The optical functions are computed by tracking the normalizing map of the one-turn map along the sequence, see the chapter :doc:`Generic Physics <mad_mod_gphys>` for the normal forms and the functions :literal:`map2bet` and :literal:`bet2map`.

Examples
--------

The optics of a ring of 8 FODO cells with the chromatic functions and a parametric optical function:

.. code-block:: lua

    local sequence, beam, twiss in MAD
    local quadrupole, sbend in MAD.element
    local printf in MAD.utility
    local els, ang = {}, 2*math.pi/16
    for c=0,7 do                                   -- 8 FODO cells of 10 m
      els[#els+1] = quadrupole('qf'..c) { at=10*c    , l=1, k1= 0.3 }
      els[#els+1] = sbend     ('ba'..c) { at=10*c+1.5, l=3, angle=ang }
      els[#els+1] = quadrupole('qd'..c) { at=10*c+5  , l=1, k1=-0.3 }
      els[#els+1] = sbend     ('bb'..c) { at=10*c+6.5, l=3, angle=ang }
    end
    local seq = sequence 'ring' { l=80, refer='entry', els }
    seq.beam = beam { particle='positron', energy=1 }
    local tws = twiss { sequence=seq, chrom=true, trkopt={'beta11-000001'} }
    printf("%.6f %.6f %.6f %.6f\n", tws.q1, tws.q2, tws.dq1, tws.dq2)
                                       -- 2.454994 1.967114 -1.628182 -1.730020
    printf("%.6f %.4f\n", tws.alfap, tws.gammatr)       -- 0.197950 2.2476
    printf("%.6f %.6f %.6f\n", tws.beta11[1], tws.dx[1], tws.Dx[1])
                                       -- 14.022062 3.462279 3.462280
    printf("%.6f\n", tws['beta11-000001'][1])            -- -17.849486
    tws:write("twiss.tfs", {'name', 's', 'beta11', 'beta22', 'dx', 'mu1'})

.. _sec.twiss.verif:

Verified properties
-------------------

The following properties of :var:`twiss` were checked against independent computations. These use the analytic transfer matrices of the sector bends, the quadrupoles and the drifts, for the FODO cells of 0.5 m quadrupoles with :math:`k_1=\pm 0.6`, 1 m drifts and sector bends of 2 m and :math:`\pi/20`. See also the optics of the rings, the dispersion, the chromaticities, the coupling and the radiation integrals in :ref:`Optics <sec.optics.verif>`.

- **Transfer line:** from a :doc:`beta0 <mad_gen_beta0>` block (:math:`\beta_{11}=12`, :math:`\alpha_{11}=-1.5`, :math:`\beta_{22}=3`, :math:`\alpha_{22}=0.7`, :math:`D_x=0.3`, :math:`D_{px}=-0.02`) through 3 cells, :literal:`beta11`, :literal:`beta22`, :literal:`alfa11`, :literal:`dx`, :literal:`mu1` and :literal:`mu2` at the exit of all the 24 elements agree with the analytic propagation :math:`\beta = M_{11}^2\beta_0 - 2M_{11}M_{12}\alpha_0 + M_{12}^2\gamma_0` and :math:`\Delta\mu = \text{atan2}(M_{12}, M_{11}\beta_0 - M_{12}\alpha_0)/2\pi` to :math:`6\cdot 10^{-15}`.
- **Chromatic functions:** with :literal:`chrom=true`, the functions :literal:`wx`, :literal:`wy` and their phases :literal:`wxp`, :literal:`wyp` at the start of a ring of 20 FODO cells without bends (:math:`k_1=\pm 0.55`, drifts of 4 m, protons of 2 GeV) agree with the centred differences of the analytic :math:`\beta` and :math:`\alpha` of the exact linear maps at :math:`\pm\delta`, to :math:`2.2\cdot 10^{-6}` relative on :literal:`wx`, and :math:`1.3\cdot 10^{-6}` on :literal:`wy`. This is the accuracy of the finite difference of :var:`twiss`, whose shift of the momentum is :math:`10^{-6}`.
- **Equilibrium emittances:** with :literal:`radiate=true`, :literal:`ex` converges at the order 4 in the slices (2 with :expr:`MAD.option.noradcor=true`) to the emittance of Sands within :math:`-5.7\cdot 10^{-6}` (relative, effect of the finite :math:`q_3`), e.g. :math:`-6.6\cdot 10^{-6}` (resp. :math:`2.1\cdot 10^{-3}`) with one slice per bend of :math:`\pi/20` and :math:`-5.9\cdot 10^{-6}` (resp. :math:`2.6\cdot 10^{-5}`) with 8 slices, see the table of :doc:`Emittances <mad_cmd_emit>`.

.. rubric:: Footnotes

.. [#f1] Initial coordinates :var:`X0` may override it by providing a beam per particle or damap. 
.. [#f7] The maps and the schemes used by each kind of element are described in the chapter :doc:`Integrators <mad_phy_integrators>`.
.. [#f2] The output of mtable in TFS files can be fully customized by the user.
.. [#f3] The fields from :literal:`name` to :literal:`lost` are set by the :var:`track` command.
.. [#f4] This field is not saved in the TFS table by default.
.. [#f5] Fields and columns starting with two underscores are protected data and never saved to TFS files.
.. [#f6] The columns from :literal:`name` to :literal:`status` are set by the :var:`track` command.
