Twiss
=====
.. _ch.cmd.twiss:

The :var:`twiss` command provides a simple interface to compute the optical functions around an orbit on top of the :var:`track` command, and the :var:`cofind` command if the search for closed orbits is requested.

Command synopsis
----------------
.. _sec.twiss.synop:

The :var:`twiss` command format is summarized in :numref:`fig-twiss-synop`, including the default setup of the attributes. Most of these attributes are set to :const:`nil` by default, meaning that :var:`twiss` relies on the :var:`track` and the :var:`cofind` commands defaults.

.. code-block:: lua
	:name: fig-twiss-synop
	:caption: Synopsis of the :var:`twiss` command with default setup.


	mtbl, mflw [, eidx] = twiss { 
		sequence=sequ,  -- sequence (required) 
		beam=nil, 	-- beam (or sequence.beam, required) 
		range=nil,  	-- range of tracking (or sequence.range) 
		dir=nil,  	-- s-direction of tracking (1 or -1) 
		s0=nil,  	-- initial s-position offset [m]
		X0=nil,  	-- initial coordinates (or damap(s), or beta block(s)) 
		O0=nil,  	-- initial coordinates of reference orbit 
		deltap=nil,  	-- initial deltap(s) 
		chrom=false,  	-- "5D" (true or dp): chromatic functions, "56D", "6D": 6D dq 
		coupling=false, -- compute optical functions for non-diagonal modes 
		trkopt=false,  	-- list of parametric optical functions to track 
		trkrdt=false,  	-- list of RDTs to track (names starting by 'f') 
		beamsize=false, -- compute rms beam sizes from the emittances 
		saveanf=nil,  	-- save the analysed normal forms in the column __nf 
		nturn=nil,  	-- number of turns to track 
		nstep=nil,  	-- number of elements to track 
		nslice=nil,  	-- number of slices (or weights) for each element 
		mapdef=2,  	-- setup for damap (true => {xy=1}, number => {xy=n}) 
		method=nil,  	-- method or order for integration (1 to 8) 
		model=nil,  	-- model for integration ('DKD' or 'TKT') 
		implicit=nil,  	-- slice implicit elements too (e.g. plots) 
		misalign=nil,  	-- consider misalignment 
		fringe=nil,  	-- enable fringe fields (see element.flags.fringe) 
		radiate=nil,  	-- radiate at slices 
		totalpath=nil,  -- variable 't' is the totalpath 
		save=true,  	-- create mtable and save results 
		title=nil,  	-- title of mtable (default seq.name) 
		observe=0,  	-- save only in observed elements (every n turns) 
		savesel=nil,  	-- save selector (predicate) 
		savemap=nil,  	-- save damap in the column __map 
		atentry=nil,  	-- action called when entering an element 
		atslice=nil,  	-- action called after each element slices 
		atexit=nil,  	-- action called when exiting an element 
		ataper=nil,  	-- action called when checking for aperture 
		atsave=nil,  	-- action called when saving in mtable 
		atdebug=fnil,  	-- action called when debugging the element maps 
		costp=nil,  	-- finite differences step for jacobian 
		coitr=nil,  	-- maximum number of iterations 
		cotol=nil,  	-- closed orbit tolerance (i.e.|dX|) 
		O1=nil,  	-- optional final coordinates translation 
		info=nil,  	-- information level (output on terminal) 
		debug=nil, 	-- debug information level (output on terminal) 
		usrdef=nil,  	-- user defined data attached to the mflow 
		mflow=nil,  	-- mflow, exclusive with other attributes 
	}

The :var:`twiss` command supports the following attributes:

.. _twiss.attr:

**sequence**
	The *sequence* to track. (no default, required). 

	Example: :expr:`sequence = lhcb1`.

**beam**
	The reference *beam* for the tracking. If no beam is provided, the command looks for a beam attached to the sequence, i.e. the attribute :literal:`seq.beam` . [#f1]_ (default: :const:`nil`).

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
	A *mappable* (or a list of *mappable*) specifying initial coordinates :literal:`{x,px,y,py, t,pt}`, damap, or beta0 block for each tracked object, i.e. particle or damap. The beta0 blocks are converted to damaps, while the coordinates are converted to damaps only if :literal:`mapdef` is specified, but both will use :literal:`mapdef` to setup the damap constructor. A closed orbit will be automatically searched for damaps built from coordinates. Each tracked object may also contain a :var:`beam` to override the reference beam, and a *logical* :literal:`nosave` to discard this object from being saved in the mtable. (default: :const:`0`). 

	Example: :expr:`X0 = { x=1e-3, px=-1e-5 }`.

**O0** 
	A *mappable* specifying initial coordinates :literal:`{x,px,y,py,t,pt}` of the reference orbit around which X0 definitions take place. If it has the attribute :literal:`cofind == true`, it will be used as an initial guess to search for the reference closed orbit. (default: :const:`0`). 

	Example: :expr:`O0 = { x=1e-4, px=-2e-5, y=-2e-4, py=1e-5 }`.

**deltap**
	A *number* (or list of *number*) specifying the initial :math:`\delta_p` to convert (using the beam) and add to the :literal:`pt` of each tracked particle or damap. (default: :const:`nil`). 

	Example: :expr:`s0 = 5000`.

**chrom**
	A *logical*, a *number* or a *string* specifying the chromatic analysis (:const:`nil` is converted to :const:`false`):

	- :literal:`"5D"` (or :const:`true`, or a number :math:`\delta_p`) adds a second set of deltaps shifted by :const:`1e-6` (or :math:`\delta_p`) to compute by finite difference the chromatic functions (see the columns added below), the synchrotron radiation integrals and the damping partition numbers of the header. These extra rows are not saved. The differences are normalized by the actual :math:`p_t` interval of each pair, i.e. all the chromatic derivatives are with respect to :math:`p_t`. The chromaticities :literal:`dq1`, :literal:`dq2`, :literal:`dq3` come from the normal form for :literal:`mapdef` of order :math:`\geq 2` (default), or from :literal:`chrom` for order 1.
	- :literal:`"56D"` adds no deltap. With cavities (6D), :literal:`dq1` and :literal:`dq2` are those of the one-turn map without cavities and radiation around the 6D closed orbit, equal to the 5D chromaticities when :math:`p_t` is closed; without :literal:`"56D"` or :literal:`"6D"` they are :const:`0` in 6D. Without cavities, :literal:`"56D"` gives the chromaticities of the normal form as :const:`false` does.
	- :literal:`"6D"` needs a 6D map with RF (else a warning is emitted and the 5D chromaticities are given). :literal:`dq1` and :literal:`dq2` are the derivatives of the tunes with respect to the RF frequencies, all scaled by :math:`f(1\pm e)`, expressed versus :math:`p_t` of the 6D fixed point by the centred finite difference :math:`dQ/dp_t = (Q(e)-Q(-e))/(p_t(e)-p_t(-e))` with :math:`e = 10^{-6}` times the slip factor. This is the chromaticity measured by an RF frequency shift; it equals the :literal:`"56D"` chromaticity only in the adiabatic limit (small :literal:`q3`). It needs :literal:`mapdef` of order :math:`\geq 2`.

	(default: :const:`false`). 

	Example: :expr:`chrom = true`.

**coupling**
	A *logical* specifying to calculate the optical functions for coupling terms in the normalized forms. (default: :const:`false`). 

	Example: :expr:`coupling = true`.

**trkopt**
	A *list* of *string* specifying the parametric optical functions to save as columns, computed as polynomials of the map and of its parameters (knobs, see :literal:`mapdef` and :doc:`DAmap <mad_mod_diffmap>`). The name is the function (:literal:`alfa`, :literal:`beta`, :literal:`gama`, :literal:`mu`, :literal:`dmu`, :literal:`dx`, :literal:`dpx`, :literal:`dy`, :literal:`dpy`, :literal:`wx`, :literal:`wxp`, :literal:`wy`, :literal:`wyp`, :literal:`alfx`, :literal:`betx`, :literal:`alfy`, :literal:`bety`, :literal:`kpa`, :literal:`ev`, :literal:`f`, :literal:`r`, :literal:`disp`) followed by its plane(s), then :literal:`'_'` and the exponents of the parameters (empty for the value), or :literal:`'-'` and the exponents of the variables and parameters, e.g. :literal:`'beta11_'` (value), :literal:`'beta11_1'` (:math:`\partial\beta_{11}/\partial k_1` for the first knob), :literal:`'mu1-000001'` (:math:`\partial\mu_1/\partial p_t` in 6D). The coefficients are partial derivatives, i.e. including the factorials of the repeated exponents. The damaps must be of order high enough, e.g. :literal:`mo=2` and :literal:`po=1` for the first derivatives of the linear optics with respect to a knob. (default: :const:`false`). 

	Example: :expr:`trkopt = {'beta11_', 'beta11_1', 'mu1_1'}`.

**trkrdt**
	A *list* of *string* specifying the resonance driving terms to save as columns (*complex*), computed from the normal form analysis at each saved row, named :literal:`'f'` followed by the exponents :literal:`jklm` (4D) or :literal:`jklmnp` (6D) of the generating function, e.g. :literal:`'f3000'`, :literal:`'f2100'`, :literal:`'f4000'`. These are nonlinear terms of total degree :math:`\geq 3`, the linear coupling RDTs :literal:`f1001` and :literal:`f1010` are obtained with :literal:`coupling=true`. The damaps must be of order :math:`\geq` the total degree of the requested RDTs, e.g. :expr:`X0 = damap {nv=6, mo=4}` for RDTs up to order 4. With :literal:`observe=1`, only the observed elements (by default :literal:`$end`) are analysed, much faster for an optimization of the RDTs at one location. (default: :const:`false`). 

	Example: :expr:`trkrdt = {'f3000', 'f2100', 'f1020', 'f4000'}`.

**beamsize**
	A *logical* specifying to calculate the rms beam sizes from the emittances :literal:`ex`, :literal:`ey`, :literal:`et` of the header. (default: :const:`false`). 

	Example: :expr:`beamsize = true`.

**saveanf**
	A *logical* specifying to save the analysed normal forms in the column :literal:`__nf`, e.g. to compute other RDTs afterwards with :literal:`mtbl.__nf[i]:gnfu'0040'`. (default: :const:`nil`). 

	Example: :expr:`saveanf = true`.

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
	A *logical* or a *damap* specification as defined by the :doc:`DAmap <mad_mod_diffmap>` module to track DA maps instead of particles coordinates. A value of :const:`true` is equivalent to invoke the *damap* constructor with :literal:`{}` as argument. A *number* :math:`n` is equivalent to :literal:`{xy=n}`, :const:`true` to :literal:`{xy=1}`, the value :const:`false` triggers an error. The default order 2 gives the chromaticities from the normal form. (default: :const:`2`). 

	Example: :expr:`mapdef = { xy=2, pt=5 }`.

**method**
	A *number* specifying the order of integration from 1 to 8, or a *string* specifying a special method of integration. Odd orders are rounded to the next even order to select the corresponding Yoshida or Boole integration schemes. The special methods are :literal:`simple` (equiv. to :literal:`DKD` order 2), :literal:`collim` (equiv. to :literal:`MKM` order 2), and :literal:`teapot` (Teapot splitting order 2). (default: :const:`nil`). 

	Example: :expr:`method = 'teapot'`.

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
	A *logical* indicating that fringe fields must be considered or a *number* specifying a bit mask to apply to all elements fringe flags defined by the element module. The value :const:`true` is equivalent to the bit mask , i.e. allow all elements (default) fringe fields. (default: :const:`nil`). 

	Example: :expr:`fringe = false`.

**radiate**
	A *logical* enabling or disabling the radiation or the *string* specifying the :literal:`'average'` type of radiation during the closed orbit search. The value :const:`true` is equivalent to :literal:`'average'` and the value :literal:`'quantum'` is converted to :literal:`'average'`. (default: :const:`nil`). 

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
	A *callable* :literal:`(elm, mflw, lw, islc)` acting as a predicate on selected elements for observation, i.e. the element is discarded if the predicate returns :const:`false`. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :const:`fnil`) 

	Example: :expr:`savesel = \\e -> mylist[e.name] ~= nil`.

**savemap**
	A *logical* indicating to save the damap in the column :literal:`__map` of the *mtable*. (default: :const:`nil`). 

	Example: :expr:`savemap = true`.

**atentry**
	A *callable* :literal:`(elm, mflw, 0, -1)` invoked at element entry. The arguments are in order, the current element, the tracked map flow, zero length and the slice index :const:`-1`. (default: :const:`fnil`). 
	  
	Example: :expr:`atentry = myaction`.

**atslice**
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element slice. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :const:`fnil`). 

	Example: :expr:`atslice = myaction`.

**atexit** 
	A *callable* :literal:`(elm, mflw, 0, -2)` invoked at element exit. The arguments are in order, the current element, the tracked map flow, zero length and the slice index . (default: :const:`fnil`). 

	Example: :expr:`atexit = myaction`.

**ataper**
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element aperture checks, by default at last slice. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. If a particle or a damap hits the aperture, then its :literal:`status="lost"` and it is removed from the list of tracked items. (default: :const:`fnil`). 

	Example: :expr:`ataper = myaction`.

**atsave**
	A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element saving steps, by default at exit. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :const:`fnil`). 

	Example: :expr:`atsave = myaction`.

**atdebug**
	A *callable* :literal:`(elm, mflw, lw, [msg], [...])` invoked at the entry and exit of element maps during the integration steps, i.e. within the slices. The arguments are in order, the current element, the tracked map flow, the length weight of the integration step and a *string* specifying a debugging message, e.g. :literal:`"map_name:0"` for entry and :literal:`":1"` for exit. If the level :literal:`debug` :math:`\geq 4` and :literal:`atdebug` is not specified, the default *function* :literal:`mdump` is used. In some cases, extra arguments could be passed to the method. (default: :const:`fnil`). 

	Example: :expr:`atdebug = myaction`.

**costp**
	A *number* specifying the finite difference step to approximate the Jacobian when damaps are disabled. If :literal:`costp` is larger than :math:`100\times`\ :literal:`cotol`, it will be adjusted to :literal:`cotol` :math:`/100` and a warning will be emitted. (default: :const:`1e-8`). 

	Example: :expr:`costp = 1e-10`.

**coitr**
	A *number* specifying the maximum number of iteration. If this threshold is reached, all the remaining tracked objects are tagged as :literal:`"unstable"`. (default: 20). 

	Example: :expr:`coitr = 5`.

**cotol**
	A *number* specifying the closed orbit tolerance. If all coordinates update of a particle or a damap are smaller than :literal:`cotol`, then it is tagged as :literal:`"stable"`. (default: :const:`1e-8`). 

	Example: :expr:`cotol = 1e-6`.

**O1**
	A *mappable* specifying the coordinates :literal:`{x,px,y,py,t,pt}` to *subtract* to the final coordinates of the particles or the damaps. (default: :const:`0`). 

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


The :var:`twiss` command returns the following objects in this order:

**mtbl** 
	A *mtable* corresponding to the augmented TFS table of the :var:`track` command with the :var:`twiss` command columns.

**mflw** 
	A *mflow* corresponding to the augmented map flow of the :var:`track` command with the :var:`twiss` command data.

**eidx**
	An optional *number* corresponding to the last tracked element index in the sequence when :literal:`nstep` was specified and stopped the command before the end of the :literal:`range`.


Twiss mtable
------------
.. _sec.track.mtable:

The :var:`twiss` command returns a *mtable* where the information described hereafter is the default list of fields written to the TFS files. [#f2]_ 

The header of the *mtable* contains the fields in the default order: [#f3]_ 

**name**
	The name of the command that created the *mtable*, e.g. :literal:`"track"`.
**type**
	The type of the *mtable*, i.e. :literal:`"track"`.
**title**
	The value of the command attribute :literal:`title`.
**origin**
	The origin of the application that created the *mtable*, e.g. :literal:`"MAD 1.0.0 OSX 64"`.
**date**
	The date of the creation of the *mtable*, e.g. :literal:`"27/05/20"`.
**time**
	The time of the creation of the *mtable*, e.g. :literal:`"19:18:36"`.
**refcol**
	The reference *column* for the *mtable* dictionnary, e.g. :literal:`"name"`.
**direction**
	The value of the command attribute :literal:`dir`.
**observe**
	The value of the command attribute :literal:`observe`.
**implicit**
	The value of the command attribute :literal:`implicit`.
**misalign**
	The value of the command attribute :literal:`misalign`.
**deltap**
	The value of the command attribute :literal:`deltap`.
**lost**
	The number of lost particle(s) or damap(s).
**chrom**
	The value of the command attribute :literal:`chrom`.
**coupling**
	The value of the command attribute :literal:`coupling`.
**length**
	The :math:`s`-length of the tracked design orbit.
**q1**
	The tunes of mode 1.
**q2**
	The tunes of mode 2.
**q3**
	The tunes of mode 3. The sign of the tune of mode 3 follows PTC: positive above the transition energy, negative below.
**alfap**
	The momentum compaction factor :math:`\alpha_p`.
**etap**
	The phase slip factor :math:`\eta_p`.
**gammatr**
	The energy gamma transition :math:`\gamma_{\text{tr}}`.
**synch_1**
	The first synchroton radiation integral.
**synch_2**
	The second synchroton radiation integral.
**synch_3**
	The third synchroton radiation integral.
**synch_4**
	The fourth synchroton radiation integral.
**synch_5**
	The fifth synchroton radiation integral.
**synch_6**
	The sixth synchroton radiation integral.
**synch_8**
	The eighth synchroton radiation integral.
**jx**
	The horizontal damping partition number :math:`J_x = 1 - I_4/I_2` from the synchrotron radiation integrals (Sands), :const:`0` without bends.
**je**
	The longitudinal damping partition number :math:`J_\epsilon = 2 + I_4/I_2` from the synchrotron radiation integrals (Sands), :const:`0` without bends.
**ex**, **ey**, **et**
	The emittances of the modes 1, 2 and 3. With :literal:`radiate`, the equilibrium emittances :math:`\epsilon_k = \sum \langle\Delta J_k\rangle / (1-|\lambda_k|^2)`, with :math:`\lambda_k` the eigenvalues of the radiating one-turn map and :math:`\langle\Delta J_k\rangle` the excitation of the invariants of the modes by the variance of the photons energy at each radiation kick of the tracking (as PTC with radiation and envelope), :const:`0` for an undamped mode. Otherwise the emittances of the beam.
**range**
	The value of the command attribute :literal:`range`. [#f4]_ 
**__seq**
	The *sequence* from the command attribute :var:`sequence`. [#f5]_

The core of the *mtable* contains the columns in the default order: [#f6]_

**name**
	The name of the element.
**kind**
	The kind of the element.
**s**
	The :math:`s`-position at the end of the element slice.
**l**
	The length from the start of the element to the end of the element slice.
**id**
	The index of the particle or damap as provided in :var:`X0`.
**x**
	The local coordinate :math:`x` at the :math:`s`-position .
**px**
	The local coordinate :math:`p_x` at the :math:`s`-position.
**y**
	The local coordinate :math:`y` at the :math:`s`-position.
**py**
	The local coordinate :math:`p_y` at the :math:`s`-position.
**t**
	The local coordinate :math:`t` at the :math:`s`-position.
**pt**
	The local coordinate :math:`p_t` at the :math:`s`-position.
**slc**
	The slice index ranging from :literal:`-2` to :literal:`nslice`.
**turn**
	The turn number.
**tdir**
	The :math:`t`-direction of the tracking in the element.
**eidx**
	The index of the element in the sequence.
**status**
	The status of the particle or damap.
**alfa11**
	The optical function :math:`\alpha` of mode 1 at the :math:`s`-position.
**beta11**
	The optical function :math:`\beta` of mode 1 at the :math:`s`-position.
**gama11**
	The optical function :math:`\gamma` of mode 1 at the :math:`s`-position.
**mu1**
	The phase advance :math:`\mu` of mode 1 at the :math:`s`-position.
**dx**
	The dispersion function of :math:`x` at the :math:`s`-position.
**dpx**
	The dispersion function of :math:`p_x` at the :math:`s`-position.
**alfa22**
	The optical function :math:`\alpha` of mode 2 at the :math:`s`-position.
**beta22**
	The optical function :math:`\beta` of mode 2 at the :math:`s`-position.
**gama22**
	The optical function :math:`\gamma` of mode 2 at the :math:`s`-position.
**mu2**
	The phase advance :math:`\mu` of mode 2 at the :math:`s`-position.
**dy**
	The dispersion function of :math:`y` at the :math:`s`-position.
**dpy**
	The dispersion function of :math:`p_y` at the :math:`s`-position.
**alfa33**
	The optical function :math:`\alpha` of mode 3 at the :math:`s`-position.
**beta33**
	The optical function :math:`\beta` of mode 3 at the :math:`s`-position.
**gama33**
	The optical function :math:`\gamma` of mode 3 at the :math:`s`-position.
**mu3**
	The phase advance :math:`\mu` of mode 3 at the :math:`s`-position, signed as the tune :literal:`q3`.
**__map**
	The damap at the :math:`s`-position. [#f5]_

The :literal:`chrom` attribute will add the following fields to the *mtable* header:

**dq1**
	The chromatic derivative of tunes of mode 1, i.e. chromaticities.
**dq2**
	The chromatic derivative of tunes of mode 2, i.e. chromaticities.
**dq3**
	The chromatic derivative of tunes of mode 3, i.e. chromaticities.

The :literal:`chrom` attribute will add the following columns to the *mtable*:

**dmu1**
	The chromatic derivative of the phase advance of mode 1 at the :math:`s`-position.
**ddx**
	The second order dispersion of :math:`x` at the :math:`s`-position, i.e. the coefficient of :math:`\delta^2` in :math:`x(\delta) = d_x\delta + dd_x\delta^2`, half the chromatic derivative of the dispersion (as the column DDX of MAD-X).
**ddpx**
	The second order dispersion of :math:`p_x` at the :math:`s`-position (coefficient of :math:`\delta^2`, as :var:`ddx`).
**wx**
	The chromatic amplitude function of mode 1 at the :math:`s`-position.
**phix**
	The chromatic phase function of mode 1 at the :math:`s`-position.
**dmu2**
	The chromatic derivative of the phase advance of mode 2 at the :math:`s`-position.
**ddy**
	The second order dispersion of :math:`y` at the :math:`s`-position (coefficient of :math:`\delta^2`, as :var:`ddx`).
**ddpy**
	The second order dispersion of :math:`p_y` at the :math:`s`-position (coefficient of :math:`\delta^2`, as :var:`ddx`).
**wy**
	The chromatic amplitude function of mode 2 at the :math:`s`-position.
**phiy**
	The chromatic phase function of mode 2 at the :math:`s`-position.

The :literal:`coupling` attribute will add the following columns to the *mtable*:

**alfa12**
	The optical function :math:`\alpha` of coupling mode 1-2 at the :math:`s`-position.
**beta12**
	The optical function :math:`\beta` of coupling mode 1-2 at the :math:`s`-position.
**gama12**
	The optical function :math:`\gamma` of coupling mode 1-2 at the :math:`s`-position.
**alfa13**
	The optical function :math:`\alpha` of coupling mode 1-3 at the :math:`s`-position.
**beta13**
	The optical function :math:`\beta` of coupling mode 1-3 at the :math:`s`-position.
**gama13**
	The optical function :math:`\gamma` of coupling mode 1-3 at the :math:`s`-position.
**alfa21**
	The optical function :math:`\alpha` of coupling mode 2-1 at the :math:`s`-position.
**beta21**
	The optical function :math:`\beta` of coupling mode 2-1 at the :math:`s`-position.
**gama21**
	The optical function :math:`\gamma` of coupling mode 2-1 at the :math:`s`-position.
**alfa23**
	The optical function :math:`\alpha` of coupling mode 2-3 at the :math:`s`-position.
**beta23**
	The optical function :math:`\beta` of coupling mode 2-3 at the :math:`s`-position.
**gama23**
	The optical function :math:`\gamma` of coupling mode 2-3 at the :math:`s`-position.
**alfa31**
	The optical function :math:`\alpha` of coupling mode 3-1 at the :math:`s`-position.
**beta31**
	The optical function :math:`\beta` of coupling mode 3-1 at the :math:`s`-position.
**gama31**
	The optical function :math:`\gamma` of coupling mode 3-1 at the :math:`s`-position.
**alfa32**
	The optical function :math:`\alpha` of coupling mode 3-2 at the :math:`s`-position.
**beta32**
	The optical function :math:`\beta` of coupling mode 3-2 at the :math:`s`-position.
**gama32**
	The optical function :math:`\gamma` of coupling mode 3-2 at the :math:`s`-position.

The :literal:`beamsize` attribute will add the following columns to the *mtable*, with :math:`\sigma_r^2 = \sum_k \epsilon_k (A_{r,2k-1}^2 + A_{r,2k}^2)` for the normalizing map :math:`A` at the :math:`s`-position, the emittances :math:`\epsilon_k` of the header and, with :literal:`radiate`, the excitation since the start added to compensate the damping of :math:`A`. Without longitudinal mode (4D), the mode 3 is replaced by :math:`\langle t^2\rangle =` :literal:`sigt`:math:`^2` and :math:`\langle p_t^2\rangle = (`:literal:`sige`:math:`/\beta)^2` of the beam:

**sigx**, **sigpx**, **sigy**, **sigpy**, **sigt**, **sigpt**
	The rms beam sizes of :math:`x`, :math:`p_x`, :math:`y`, :math:`p_y`, :math:`t` and :math:`p_t` at the :math:`s`-position.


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


.. rubric:: Footnotes

.. [#f1] Initial coordinates :var:`X0` may override it by providing a beam per particle or damap. 
.. [#f7] The :literal:`TKT` scheme (Yoshida) is automatically converted to the :literal:`MKM` scheme (Boole) when appropriate.
.. [#f2] The output of mtable in TFS files can be fully customized by the user.
.. [#f3] The fields from :literal:`name` to :literal:`lost` are set by the :var:`track` command
.. [#f4] This field is not saved in the TFS table by default.
.. [#f5] Fields and columns starting with two underscores are protected data and never saved to TFS files.
.. [#f6] The column from :literal:`name` to :literal:`status` are set by the :var:`track` command.
