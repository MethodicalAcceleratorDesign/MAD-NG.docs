Track
=====
.. _ch.cmd.track:

The :var:`track` command provides a simple interface to the *dynamic* tracking code. [#f1]_ The dynamic tracking can be used to track the particles in the :ref:`local reference system <sec.phy.lrs>` while running through the elements of a sequence. The particles coordinates can be expressed in the :ref:`global reference system <sec.phy.grs>` by changing from the local to the global frames using the information delivered by the :doc:`survey <mad_cmd_survey>` command.


.. code-block:: lua
    :caption: Synopsis of the :var:`track` command with default setup.
    :name: fig-track-synop

    mtbl, mflw [, eidx, elm] = track {
        sequence=sequ,   -- sequence (required)
        beam=nil,        -- beam (or sequence.beam, required)
        range=nil,       -- range of tracking (or sequence.range)
        dir=1,           -- s-direction of tracking (1 or -1)
        s0=0,            -- initial s-position offset [m]
        X0=0,            -- initial coordinates (or damap(s), or beta block(s))
        O0=0,            -- initial coordinates of reference orbit
        deltap=0,        -- initial deltap(s)
        nturn=1,         -- number of turns to track
        nstep=-1,        -- number of elements to track
        nslice=1,        -- number of slices (or weights) for each element
        secnmul=false,   -- maximum number of curved multipoles for sbends
        mapdef=false,    -- setup for damap (or list of, true => {xy=1})
        method=2,        -- method or order for integration (1 to 8)
        model='TKT',     -- model for integration ('DKD' or 'TKT')
        implicit=false,  -- slice implicit elements too (e.g. plots)
        misalign=false,  -- consider misalignments
        aperture=false,  -- default aperture
        fringe=true,     -- enable fringe fields (see element.flags.fringe)
        frngmax=2,       -- maximum multipole order of fringe fields
        radiate=false,   -- radiate at slices ('damping', 'quantum', 'photon')
        taper=false,     -- tapering compensation (true => 3 passes)
        nocavity=false,  -- disable rfcavities (i.e. enforce 5D)
        totalpath=false, -- variable 't' is the totalpath
        cmap=true,       -- use the compiled maps when available
        save=true,       -- create mtable and save results
        aper=true,       -- check aperture (or slice selector name)
        observe=1,       -- save only in observed elements (every n turns)
        reserve=0,       -- preallocate n rows (0: guess)
        savesel=fnil,    -- save selector (predicate)
        apersel=fnil,    -- aperture selector (predicate)
        savemap=false,   -- save damap in the column __map
        atentry=fnil,    -- action called when entering an element
        atslice=fnil,    -- action called after each element slices
        atexit=fnil,     -- action called when exiting an element
        ataper=fnil,     -- action called when checking for aperture
        atsave=fnil,     -- action called when saving in mtable
        atdebug=fnil,    -- action called when debugging the element maps
        coitr=nil,       -- closed orbit search (O0=true): maximum iterations
        cotol=nil,       -- closed orbit search (O0=true): tolerance
        costp=nil,       -- closed orbit search (O0=true): jacobian step
        O1=nil,          -- closed orbit search (O0=true): final translation
        info=nil,        -- information level (output on terminal)
        debug=nil,       -- debug information level (output on terminal)
        usrdef=nil,      -- user defined data attached to the mflow
        mflow=nil,       -- mflow, exclusive with other attributes except nstep
    }

.. _sec.track.synop:

Command synopsis
----------------

| The :var:`track` command format is summarized in :numref:`fig-track-synop`, including the default setup of the attributes.  
| The :var:`track` command supports the following attributes:

**sequence**
    The *sequence* to track. (no default, required). 

    Example: :expr:`sequence = lhcb1`.

**beam** 
    The reference *beam* for the tracking. If no beam is provided, the command looks for a beam attached to the sequence, i.e. the attribute :literal:`seq.beam`. [#f2]_ (default: :const:`nil`). 

    Example: :expr:`beam = beam 'lhcbeam' { ... }` where ... are the *beam-attributes*.

**range** 
    A *range* specifying the span of the sequence track. If no range is provided, the command looks for a range attached to the sequence, i.e. the attribute :attr:`seq.range`. (default: :const:`nil`). 

    Example: :expr:`range = "S.DS.L8.B1/E.DS.R8.B1"`.

**dir**
    The :math:`s`-direction of the tracking: :const:`1` forward, :const:`-1` backward. (default: :const:`1`) This is the track direction *sdir*, see :ref:`Directions and misalignments <sec.elm.directions>`. 

    Example: :expr:`dir = -1`.

**s0** 
    A *number* specifying the initial :math:`s`-position offset. (default: :math:`0` [m]). 

    Example: :expr:`s0 = 5000`.

**X0** 
    A *mappable* (or a list of *mappable*) specifying initial coordinates :literal:`{x,px,y,py,t,pt}`, damap, beta block or normal form for each tracked object, i.e. particle or damap. The coordinates of :literal:`O0` are added to each object. The objects with a status :literal:`"unstable"`, :literal:`"singular"` or :literal:`"lost"` (e.g. from a previous command) are skipped. The damaps must have at least 6 variables, and :literal:`track` warns when their orders do not fit the tracking (see :doc:`DAmap <mad_mod_diffmap>`): :literal:`x`, :literal:`px`, :literal:`y`, :literal:`py` not of the variables order, :literal:`t` or :literal:`pt` of an order above it, :literal:`t` allocated below :math:`1+po` or :literal:`pt` below :math:`\max(no_{pt},2)+po`, and at the end when :literal:`pt` changed (6D: RF elements, radiation, :literal:`changenrj`, :literal:`genmap`; compared to its entry value within :const:`eps`) while :literal:`t` or :literal:`pt` have an order below the variables order. The beta blocks are converted to damaps, while the coordinates are converted to damaps only if :literal:`mapdef` is specified, but both will use :literal:`mapdef` to setup the damap constructor. Each tracked object may also contain a :var:`beam` to override the reference beam, a *logical* :literal:`nosave` to discard this object from being saved in the mtable, a *logical* :literal:`nocopy` to track the object in place, a *number* :literal:`rfdf` to scale all the RF frequencies by :math:`1+\text{rfdf}` for this object (absolute RF phases kept), a final translation :literal:`O1` used by :var:`cofind`, and a *logical* :literal:`ref` to select the reference of the on-the-fly tapering (first tracked object by default). The objects receive an :literal:`id` (their order) and a :literal:`status`: :literal:`"Xset"` (coordinates), :literal:`"Mset"` (damap), :literal:`"Aset"` (beta block, normal form, or damap already with this status), then :literal:`"lost"` if they hit the aperture. (default: :const:`0`). 

    Example: :expr:`X0 = { x=1e-3, px=-1e-5 }`.

**O0**
    A *mappable* (or a damap) specifying initial coordinates :literal:`{x,px,y,py,t,pt}` of the reference orbit around which X0 definitions take place. If it has the attribute :expr:`cofind == true`, it will be used as an initial guess to search for the reference closed orbit with :var:`cofind`, and a warning is emitted if the search fails. The value :const:`true` is equivalent to :expr:`{0,0,0,0,0,0, cofind=true}`. (default: :const:`0`). 

    Example: :expr:`O0 = { x=1e-4, px=-2e-5, y=-2e-4, py=1e-5 }`.

**deltap**
    A *number* (or an *iterable* of *number*, e.g. a list, a vector or a range) specifying the initial relative momentum deviation :math:`\delta_p` to convert into :math:`p_t` (using the beam of the object) and to add to the :literal:`pt` of each tracked particle or damap. Each :math:`\delta_p` of the list duplicates :literal:`X0`, i.e. :literal:`#X0*#deltap` objects are tracked. (default: :const:`0`). 

    Example: :expr:`deltap = {-1e-3, 0, 1e-3}`.

**nturn**
    A *number* specifying the number of turns to track. (default: :const:`1`). 

    Example: :expr:`nturn = 2`.

**nstep**
    A *number* specifying the number of elements to track. A negative value will track all elements of the range for all the turns. When the command stops before the end, it returns the index of the last tracked element and the element, and the tracking can be resumed with the attribute :literal:`mflow`. (default: :const:`-1`). 

    Example: :expr:`nstep = 1`.

**nslice** 
    A *number* specifying the number of slices or an *iterable* of length weights or a *callable* :literal:`(elm, mflw, lw)` returning one of the two previous forms, see :doc:`Integrators <mad_phy_integrators>`. The arguments of the callable are in order, the current element, the tracked map flow, and the length weight of the step. This attribute can be locally overridden by the element. A *number* of the command, the length of its *iterable*, or :const:`1` for a *callable*, is the minimum number of slices of the elements sliced by a number (also by the *callable* of an element returning a number), while slice weights, of the element or of the command, are kept as they are. (default: :const:`1`). 

    Example: :expr:`nslice = 5`.

**secnmul**
    A *number* specifying the number of degrees of the curved multipole fields of the bending elements, or a strategy: :const:`-1` (default) chooses the smallest number reaching the precision of the full series for the order of the damaps and the largest amplitude of the orbits in the element, including the deviation of the drifts of the :literal:`DKD` model (truncation error :math:`\propto (hr)^n`), :const:`-2` uses the order of the damaps plus the number of multipoles plus one. The number is capped at 22. An explicit number below the number of multipoles drops the highest multipoles, see :doc:`Dynamic Maps <mad_phy_dynmap>`. This attribute can be locally overridden by the element. (default: :const:`false`, i.e. :const:`-1`).

    Example: :expr:`secnmul = 8`.

**mapdef** 
    A *logical*, a *number* or a *damap* specification as defined by the :doc:`DAmap <mad_mod_diffmap>` module to track DA maps instead of particles coordinates. A *number* :literal:`n` is equivalent to :expr:`{xy=n}`, i.e. the order of the damaps, and :const:`true` to :expr:`{xy=1}`. The coordinates of :literal:`X0` are then converted to damaps, while beta blocks are always converted to damaps. A list of specifications gives one specification per object of :literal:`X0`. (default: :const:`false`). 

    Example: :expr:`mapdef = { xy=3, pt=2 }`.

**method** 
    A *number* specifying the order of integration from 1 to 8, or a *string* specifying a special method of integration. Odd orders are rounded to the next even order to select the corresponding Yoshida integration schemes (orders 2, 4, 6, 8). The special methods are :literal:`'simple'` (Yoshida order 2), :literal:`'collim'` (:literal:`KMK` order 2, i.e. Boole's rule), and :literal:`'teapot2'`, :literal:`'teapot3'`, :literal:`'teapot4'` (Teapot splitting with 2, 3 or 4 kicks per slice), see :doc:`Integrators <mad_phy_integrators>`. This attribute can be locally overridden by the element. The criteria are summarized with measurements in :ref:`Minimum order <sec.intrg.minorder>`. A numerical order of the command is raised for the elements whose kicks are not exact at the order :const:`2` (the drift-kick splitting is exact only for a dipole kick in a drift, up to the path length), while a method of the element or a named method is kept and the number of slices is never changed:

    - to :const:`4` at least when the kicks hold a gradient or a higher multipole (field errors included), whatever the kind of the element except a :var:`quadrupole` of model :literal:`'DKD'` without sextupole or higher component, which keeps the method: in a straight body :math:`\beta` is quadratic and :math:`D` linear in :math:`s`, hence the integrands of the linear optics, e.g. the tune shift :math:`\int K\beta\,ds` and the chromaticity :math:`\int k_2 D\beta\,ds`, are polynomials of degree 2 and 3, integrated exactly by the order 4 (exact to the degree 3), while the order 2 leaves the relative error :math:`l^2(\beta D)''/(24\,\beta D)`, amplified by the correction of the chromaticity. E.g. a ring of 10 FODO cells (sextupoles of 0.5 m, :math:`k_2=4` and :math:`-6`, one slice, protons of 450 GeV) gives :math:`dq_1` = 46.15738 with the order 2, 46.2043161, 46.2043163 and 46.2043163 with the orders 4, 6 and 8 and 46.2043163 with the order 8 and 16 slices. The orders above 4 gain :math:`O(l^4)`, not significant: they come only from the phase below;
    - to :const:`6` at least for a dipole kick above 1 mrad per slice, the path length error of a kick :math:`\theta` over :math:`l` being :math:`\theta^2l/12` at the order 2 and :math:`0.04\,\theta^4l` at the order 4 (also the poles of the :var:`wiggler` and the AC dipoles, which have no other minimum), but not for the dipole fields :literal:`k0`, :literal:`k0s` of a quadrupole with gradient, without :literal:`angle` or with :literal:`angle` and :literal:`straight_field=true`, which are in its exact map;
    - to the first of :const:`2`, :const:`4`, :const:`6`, :const:`8` for these dipole fields of a quadrupole, such that the estimated error of the matrix of the element with its slices, a function of the kick :math:`\theta=|k_0|l`, of :math:`u=|k_1|l^2` and of the plane of the dipole, is below :math:`3\cdot 10^{-5}` (lengths in units of :math:`l`). For one slice, the order 2 is kept up to 15.5 mrad for :math:`u\to 0` (estimate :math:`\theta^2/8`), 20.2 mrad for :math:`u=0.5` in the focusing plane and 11.9 mrad in the defocusing plane. For a quadrupole with :literal:`angle` and :literal:`straight_field=true`, the orbit enters the body with :math:`\sin(\text{angle}/2)`, which is part of the estimate: for one slice, :math:`l=1` and :math:`k_0l` equal to the angle, the order 2 is kept up to 16.4 mrad for :math:`k_1=0.5` and 14.8 mrad for :math:`k_1=-0.5`. When the order 2 is kept, the kicks are at the nodes of Simpson (both ends and the middle of each slice) instead of the middle and the matrix has the accuracy of the order 4, while :literal:`method=2` on the element keeps the kick in the middle. If no order is below, the one with the smallest estimate is taken with the warning "dipole kick integrated too coarsely" (see below), see :ref:`Quadrupole with a dipole field <sec.dynmap.quadk0>` for the coefficients and the measured errors;
    - then to the first of :const:`2`, :const:`4`, :const:`6`, :const:`8` such that :math:`\phi = \sqrt{|G|\,l}\; w \leq 0.02, 0.18, 0.5, 0.7`, where :math:`G = \sum_{n\geq 2} (n-1)|\text{knl}_n|\,r^{n-2}/(n-1)!/l` is the local gradient of the kicks at the reference amplitude :math:`r = 10^{-3}` m times the charge of the particle (the field of the :var:`wire` at the orbit), plus the focusing of the exact map around the kicks, i.e. :math:`k_1` of a quadrupole and :math:`(k_s/2)^2` of a solenoid, which does not commute with the kicks (e.g. a quadrupole of 1 m with :math:`k_1=0.1` and :math:`k_2=1` at 1 mm: :math:`6.1\cdot 10^{-9}` with one slice of the order 2, i.e. 1.3% of the kick of the sextupole, :math:`4.8\cdot 10^{-14}` with the order 6), and :math:`w` the weight of the longest slice (:math:`1/\text{nslice}` for a number of slices), computed from the slicing as the integrators do, also for a *callable* :literal:`nslice`. At these bounds the error of the linear map of one slice against the matrix of a sector with gradient is :math:`3\cdot 10^{-5}` to :math:`4\cdot 10^{-5}`, the lengths being in units of the slice length. If :math:`\phi > 0.7`, the order is :const:`8` with the warning "gradient integrated too coarsely" (see below);
    - the thick RF elements keep the method for the RF field: their Gauss-Legendre kicks integrate the RF phase in the slice and the remaining coupling of the drifts and the kicks goes with the slip of the time of flight :math:`1/(\beta\gamma)^2` (one slice of 1.46 :math:`\lambda` at 10 MV/m: protons of 450 GeV at the rounding for the methods 2, 4 and 6, protons of 1 GeV kinetic :math:`7.3\cdot 10^{-9}`, :math:`1.3\cdot 10^{-9}` and :math:`7.7\cdot 10^{-10}`), while their multipoles follow the rules above on the strengths divided by :math:`P_0c`, and the :var:`crabcavity` the rule of the dipole kick.

    The command never changes :literal:`nslice`. At most one of the two warnings above is emitted per command, for the first such element, and by a later command only if the element, the method, its number of slices or the recommendation differ. They recommend :literal:`nslice=N`, the smallest number of equal slices that brings this element below the bound of its rule, computed for this element only (another element may need more): :math:`N=\lceil\sqrt{|G|\,l}/0.7\rceil` for the gradient, the first :math:`N \leq 1000` with an estimate below :math:`3\cdot 10^{-5}` for the dipole kick (else "more than 1000 slices"). It is set on the element (local) or on the command (global: a *number* of the command is the minimum number of slices of all the elements, see :literal:`nslice`), and on the element only when the element has its own slice weights, which replace the :literal:`nslice` of the command. The bound of the gradient is per slice, not an error of the matrix: e.g. a :var:`sbend` of 1.5 m with an angle of 0.01 rad and :math:`k_1=-9` (fringe=0, damap of order 1, method 8 from the rule) gets :math:`N=7`, and the relative error of its largest entry, :math:`R_{21}=\kappa\sinh(\kappa l)` with :math:`\kappa=\sqrt{-k_1-(\text{angle}/l)^2}`, is :math:`1.4\cdot 10^{9}` with one slice, :math:`3.3\cdot 10^{-4}` with 6, :math:`7.7\cdot 10^{-5}` with 7 and :math:`2.2\cdot 10^{-5}` with 8. The estimate of the dipole kick is of first order in the kick: a quadrupole of 1 m with :math:`k_1=-4` and a kick of 0.3 rad gets :math:`N=4`, which leaves :math:`2.1\cdot 10^{-4}` on the matrix (absolute, against 64 slices of the order 8, protons of 450 GeV, fringe=0), and 6 slices :math:`2.8\cdot 10^{-5}`.

    E.g. (bitwise checks against the method set on the element, protons of 10 GeV, one slice): a kicker of 1 m gives the order 2 for 0.1 mrad, 6 for 2 mrad and 2 for 2 mrad in 4 slices; a sextupole of 1 m gives 4, 4, 6, 8 for :math:`k_2 = 0.01, 1, 100, 300`; a quadrupole of 1 m with :math:`k_1=0.1` and :math:`k_2=1` gives 6, and of 0.2 m with :math:`k_1=0.01` gives 4; an :var:`sbend` of 2 m and 0.1 rad gives 4 with :math:`k_1=10^{-4}` and 6 with :math:`k_1=0.05`; a solenoid of 2 m with :math:`k_s=0.05` and :math:`\text{knl}_2=0.001` gives 4, with :math:`k_s=0.5` and :math:`\text{knl}_2=0.01` gives 8 (:math:`\phi=0.52`); a :var:`wire` of 1 m and 100 A at 1 cm gives 4; a wiggler of 1 m with 10 poles and 2 mrad gives 6; a quadrupole of 1 m with :math:`k_1=0.5` gives 2 (nodes of Simpson) for :math:`k_0` = 10 and 20 mrad, 4 for 21 and 54 mrad and 6 for 80 mrad, and with :math:`k_1=-0.5` gives 2 (nodes of Simpson) for 10 mrad, 4 for 12 and 30 mrad and 6 for 50 mrad; a pure quadrupole, a pure solenoid and a cavity of 1 m at 400 MHz (protons of 1 GeV kinetic) stay at 2, and a crab cavity of 10 MV over 1 m goes to 6. A bending magnet without multipoles, also of weak or zero field, is one exact map per slice (see :ref:`Elements <sec.dynmap.elements>` in :doc:`Dynamic Maps <mad_phy_dynmap>`), hence its method does not matter (methods 2 and 8 equal bitwise for an angle of :math:`10^{-9}` or :math:`10^{-4}` with a matched field, and an angle of :math:`10^{-2}` without field). The errors at one slice decrease with the order at a cost of a factor 3 to 5 for the damaps. (default: :const:`2`). 

    Example: :expr:`method = 'teapot2'`.

**model** 
    A *string* specifying the integration model, either :literal:`'DKD'` for *Drift-Kick-Drift* thin lens integration or :literal:`'TKT'` for *Thick-Kick-Thick* thick lens integration. [#f3]_ (default: :literal:`'TKT'`)  

    Example: :expr:`model = 'DKD'`.

**implicit**
    A *logical* indicating that implicit elements must be sliced too, e.g. for smooth plotting. (default: :const:`false`). 

    Example: :expr:`implicit = true`.

**misalign**
    A *logical* indicating that the misalignments of the elements (alignment errors) must be considered. (default: :const:`false`). 

    Example: :expr:`misalign = true`.

**aperture**
    A *mappable* specifying the default aperture to consider when it is missing at element level, e.g. in implicit drifts. If it is not provided, the command uses the aperture of the sequence :literal:`seq.aperture`, or :expr:`{kind='circle', 1}` (radius 1 m) if the latter is also missing. (default: :const:`false`). 

    Example: :expr:`aperture = {kind='square', 10}`.

**fringe**
    A *logical* indicating that fringe fields must be considered or a *number* specifying a bit mask to apply to all elements fringe flags defined by the element module. The value :const:`true` is equivalent to the bit mask :const:`-1`, i.e. allow all the fringe fields enabled by the elements, and :const:`false` to :const:`0`, i.e. disable all the fringe fields. (default: :const:`true`). 

    Example: :expr:`fringe = false`.

**frngmax**
    A *number* specifying the maximum multipole order of the fringe fields for the elements without their own :literal:`frngmax`, a value set on an element taking precedence. (default: :const:`2`, i.e. quadrupole). 

    Example: :expr:`frngmax = 4`.

**radiate**
    A *logical* enabling or disabling the radiation or a *string* specifying the type of radiation: :literal:`'damping'` (or :literal:`'average'`) for the average energy loss, :literal:`'quantum'` for the photons drawn from the synchrotron spectrum, and :literal:`'photon'` for :literal:`'quantum'` with the tracking of the emitted photons. The radiation is applied at both ends of each slice for half of the slice, and a trailing :literal:`'+'` (e.g. :literal:`'damping+'`) radiates at the entry of each slice, tracks the slice again from the radiated entry, then radiates at its exit, see :doc:`Radiation <mad_phy_radiation>`. The value :const:`true` is equivalent to :literal:`'damping'`. The tapering (:literal:`taper`) enforces :literal:`'damping'`, with a warning if :literal:`'quantum'` or :literal:`'photon'` was asked, and the damaps support only :literal:`'damping'` (an error is raised otherwise). Any other string raises an error. The header :literal:`radiate` of the *mtable* records the final value. (default: :const:`false`). 

    Example: :expr:`radiate = 'quantum'`.

**taper**
    A *logical* or a *number* enabling the tapering compensation of the energy lost by radiation. During the first :literal:`taper` turns, the attribute :literal:`ktap` of each radiating element is set on-the-fly to the mean of the relative momentum deviations of the reference object at the entry and at the exit of the element (see :literal:`ref` in :literal:`X0`, the first object by default), and the strengths of the elements are scaled by :math:`1+\text{ktap}` while radiation is on. The value :const:`true` is equivalent to :const:`3` turns and :const:`false` to :const:`0`, except in the closed orbit search of :doc:`cofind <mad_cmd_cofind>` and :doc:`twiss <mad_cmd_twiss>` (see below). The :literal:`ktap` of a turn comes from the losses with the :literal:`ktap` of the turn before, hence a single turn is not converged, and the command :doc:`taper <mad_cmd_taper>` repeats the passes up to the fixed point. The attributes :literal:`ktap` are kept in the elements after the command. The tapering enforces the :literal:`'damping'` radiation. In :var:`cofind` and :var:`twiss`, :const:`true` converges the closed orbit and the :literal:`ktap` together, see the attribute :literal:`taper` of :doc:`cofind <mad_cmd_cofind>`, and a *number* :literal:`n` updates :literal:`ktap` during the :literal:`n` first iterations. See also the :doc:`taper <mad_cmd_taper>` command. (default: :const:`false`). 

    Example: :expr:`taper = 2`.

**nocavity**
    A *logical* disabling the RF cavities, i.e. enforcing the 5D tracking. (default: :const:`false`). 

    Example: :expr:`nocavity = true`.

**totalpath** 
    A *logical* indicating to use the totalpath for the fifth variable :literal:`'t'` instead of the local path, i.e. :math:`t=-cT` with :math:`T` the total time of flight (:math:`-s/\beta` for the reference particle), while the local path is :math:`t=s/\beta_0-cT`. The column :literal:`t` of the *mtable* is then :math:`cT` (see :ref:`track mtable <sec.track.mtable>`). (default: :const:`false`). 

    Example: :expr:`totalpath = true`.

**cmap**
    A *logical* enabling the use of the compiled maps when they are available, i.e. for the damaps of the same beam (momentum, velocity and charge), the particles being always tracked by the maps of Lua. The results are the same as with :const:`false`, bit for bit. (default: :const:`true`). 

    Example: :expr:`cmap = false`.

**save** 
    A *logical* specifying to create a *mtable* and record tracking information at the observation points. The :literal:`save` attribute can also be a *string* naming a slice selector, see :ref:`slice selectors <sec.track.slcsel>`, specifying the saving positions in the observed elements, e.g. :literal:`"atentry"`, :literal:`"atslice"`, :literal:`"atexit"` (i.e. :const:`true`), :literal:`"atbound"` or :literal:`"atall"`. (default: :const:`true`). 

    Example: :expr:`save = false`.

**aper**
    A *logical* or a *string* enabling the checks of the aperture of the elements, or the name of a slice selector (see :ref:`slice selectors <sec.track.slcsel>`) specifying where the aperture is checked. The value :const:`true` means at the end of the body of the element (selector :literal:`"atend"`, in the frame of the element), and at the exit for the markers. The objects hitting the aperture get the status :literal:`"lost"`, are saved in the *mtable* at the position of the loss, and are removed from the tracking. (default: :const:`true`). 

    Example: :expr:`aper = false`.

**observe** 
    A *number* specifying the observation points to consider for recording the tracking information. A zero value will consider all elements, while a positive value will consider the observed elements only, checked with method :meth:`:is_observed`, every :literal:`observe` :math:`>0` turns. By default, only the end marker :literal:`$end` of a sequence is observed, i.e. :expr:`observe=1` saves only the rows at the end of each turn, see :doc:`sequence <mad_gen_sequence>` to select observed elements. (default: :const:`1` ). 

    Example: :expr:`observe = 1`.

**reserve**
    A *number* specifying the number of rows to preallocate in the mtable, :const:`0` lets the command guess it. (default: :const:`0`). 

    Example: :expr:`reserve = 10000`.

**savesel**
    A *callable* :literal:`(elm, mflw, lw, islc)` selecting the steps where to save in the mtable, replacing the slice selector given by :literal:`save`, see :ref:`slice selectors <sec.track.slcsel>`. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. The predicate is also called once without element (:literal:`elm=nil`) and with each kind of slice index to determine the steps to consider, hence it must handle :literal:`elm=nil`. (default: :literal:`fnil`) 

    Example: :expr:`savesel = \\e,_,_,i -> i == -2 and (not e or mylist[e.name] ~= nil)`, i.e. at exit of the elements of :literal:`mylist`.

**savemap** 
    A *logical* indicating to save a copy of the damap in the column :literal:`__map` of the *mtable*, or :const:`1` to save only its matrix (first order). (default: :const:`false`). 

    Example: :expr:`savemap = true`.

**apersel**
    A *callable* :literal:`(elm, mflw, lw, islc)` selecting the steps where to check the aperture, replacing the slice selector given by :literal:`aper`. As for :literal:`savesel`, the predicate is also called once without element (:literal:`elm=nil`) to determine the steps to consider, hence it must handle :literal:`elm=nil`. (default: :const:`fnil`). 

    Example: :expr:`apersel = \\e,_,_,i -> i == -4 and (not e or e.kind == 'collimator')`, i.e. at the end of the body of the collimators.

**atentry** 
    A *callable* :literal:`(elm, mflw, lw, islc)` invoked at the entry of the elements, before and after the entry patches. The arguments are in order, the current element, the tracked map flow, the direction :literal:`lw` (:math:`\pm 1`) and the slice index :literal:`islc`, i.e. :literal:`-1` before the entry patches and :literal:`-3` after them (only :literal:`-1` for the patches, and never called for the markers). (default: :literal:`fnil`). 

    Example: :expr:`atentry = myaction`.

**atslice** 
    A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element slice. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :literal:`fnil`). 

    Example: :expr:`atslice = myaction`.

**atexit** 
    A *callable* :literal:`(elm, mflw, lw, islc)` invoked at the exit of the elements, before and after the exit patches. The arguments are in order, the current element, the tracked map flow, the opposite direction :literal:`lw` (:math:`\mp 1`) and the slice index :literal:`islc`, i.e. :literal:`-4` before the exit patches and :literal:`-2` after them (only :literal:`-2` for the patches and the markers, see :ref:`slice selectors <sec.track.slcsel>`). (default: :literal:`fnil`). 

    Example: :expr:`atexit = myaction`.

**ataper** 
    A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element aperture checks, by default at the end of the body (slice index :literal:`-4`). The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. If a particle or a damap hits the aperture, then its :literal:`status = "lost"` and it is removed from the list of tracked items. (default: :literal:`fnil`). 

    Example: :expr:`ataper = myaction`.

**atsave** 
    A *callable* :literal:`(elm, mflw, lw, islc)` invoked at element saving steps, by default at exit. The arguments are in order, the current element, the tracked map flow, the length weight of the slice and the slice index. (default: :literal:`fnil`). 

    Example: :expr:`atsave = myaction`.

**atdebug** 
    A *callable* :literal:`(elm, mflw, lw, [msg], [...])` invoked at the entry and exit of element maps during the integration steps, i.e. within the slices. The arguments are in order, the current element, the tracked map flow, the length weight of the integration step and a *string* specifying a debugging message, e.g. :literal:`"map_name:0"` for entry and :literal:`":1"` for exit. If the level :literal:`debug` :math:`\geq 4` and :literal:`atdebug` is not specified, the default *function* :literal:`mdump` is used. In some cases, extra arguments could be passed to the method. (default: :literal:`fnil`). 

    Example: :expr:`atdebug = myaction`.

**coitr**, **cotol**, **costp**, **O1**
    The setup of the closed orbit search done by :var:`cofind` when :literal:`O0` has :literal:`cofind == true` (or :expr:`O0 = true`), see :doc:`cofind <mad_cmd_cofind>` for their meaning. (default: :const:`nil`, i.e. the defaults of :var:`cofind`). 

    Example: :expr:`cotol = 1e-10`.

**info**
    A *number* specifying the information level to control the verbosity of the output on the console. (default: :const:`nil`).

    Example: :expr:`info = 2`.

**debug**
    A *number* specifying the debug level to perform extra assertions and to control the verbosity of the output on the console. (default: :const:`nil`). 

    Example: :expr:`debug = 2`.

**usrdef** 
    Any user defined data that will be attached to the tracked map flow, which is internally passed to the elements method :meth:`:track` and to their underlying maps. (default: :const:`nil`). 

    Example: :expr:`usrdef = { myvar=somevalue }`.

**mflow** 
    An *mflow* containing the current state of a :var:`track` command. If a map flow is provided, all attributes are discarded except :literal:`nstep`, :literal:`info` and :literal:`debug`, as the command was already set up upon its creation. (default: :const:`nil`). 

    Example: :expr:`mflow = mflow0`.


The :var:`track` command returns the following objects in this order:

**mtbl** 
    An *mtable* corresponding to the TFS table of the :var:`track` command.

**mflw**
    An *mflow* corresponding to the map flow of the :var:`track` command.

**eidx**
    An optional *number* corresponding to the index in the sequence of the last element tracked when the command stopped before the end of the :literal:`range`, i.e. when :literal:`nstep` was reached or when all the objects were lost. (:const:`nil` otherwise).

**elm**
    An optional *element* corresponding to :literal:`eidx`. (:const:`nil` otherwise).


Track mtable
------------
.. _sec.track.mtable:

The :var:`track` command returns a *mtable* where the information described hereafter is the default list of fields written to the TFS files. [#f4]_ 

The header of the *mtable* contains the fields in the default order:

**name**
    The name of the sequence, i.e. :literal:`seq.name`.
**type**
    The type of the *mtable*, i.e. :literal:`"track"`.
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
**radiate**
    The type of radiation, i.e. :const:`false`, :literal:`"damping"`, :literal:`"quantum"` or :literal:`"photon"`, with a trailing :literal:`"+"` if requested, see the command attribute :literal:`radiate`.
**totalpath**
    The value of the command attribute :literal:`totalpath`.
**particle**
    The name of the particle of the reference beam, e.g. :literal:`"positron"`.
**energy**
    The energy of the reference beam [GeV].
**deltap**
    The value of the command attribute :literal:`deltap`.
**lost**
    The number of lost particle(s) or damap(s).

The *mtable* has also the attributes :literal:`range`, :literal:`taper` and :literal:`reserve` (the values of the command attributes, the latter possibly guessed), [#f5]_ :literal:`__seq`, the *sequence* from the command attribute :var:`sequence`, and :literal:`__beam`, the *beam* used by the command (attribute :literal:`beam`, else :literal:`seq.beam`), kept even if :literal:`seq.beam` is changed later. [#f6]_

The core of the *mtable* contains the columns in the default order:

**name**
    The name of the element.
**kind**
    The kind of the element.
**s**
    The :math:`s`-position of the row, i.e. at the position of the slice in the element, cumulated over the turns and offset by :literal:`s0` [m].
**l**
    The length from the start of the element to the position of the row [m], i.e. :const:`0` at entry and the length of the element at exit (signed by the :math:`s`-direction).
**id**
    The index of the particle or damap as provided in :var:`X0` (and :literal:`deltap`).
**x**
    The local coordinate :math:`x` at the :math:`s`-position [m].
**px**
    The local coordinate :math:`p_x` at the :math:`s`-position [1].
**y**
    The local coordinate :math:`y` at the :math:`s`-position [m].
**py**
    The local coordinate :math:`p_y` at the :math:`s`-position [1].
**t**
    The local coordinate :math:`t` at the :math:`s`-position [m], or with :literal:`totalpath=true` its opposite :math:`cT`, i.e. :math:`c` times the time of flight (e.g. :math:`L/\beta` for a drift of length :math:`L`), while the objects keep :math:`t=-cT`.
**pt**
    The local coordinate :math:`p_t` at the :math:`s`-position [1].
**pc**
    The reference momentum :math:`P_0c` of the beam of the object, in which :math:`p_t` is expressed [GeV].
**ktap**
    The tapering factor :literal:`ktap` of the element, see the command attribute :literal:`taper`.
**slc**
    The slice index ranging from :literal:`-4` to :literal:`nslice`, see :ref:`slice selectors <sec.track.slcsel>`.
**turn**
    The turn number, starting at :const:`1`.
**tdir**
    The :math:`t`-direction of the tracking in the element, i.e. the product of the :math:`s`-direction :literal:`dir` and of the direction of the sequence :literal:`seq.dir`.
**eidx**
    The index of the element in the sequence, or this index plus (or minus) :const:`0.5` for an implicit drift following the element in the :math:`s`-direction.
**sidx**
    The index of the sub-element in the element, :const:`0` for the element itself.
**status**
    The status of the particle or damap.
**__map**
    The damap at the :math:`s`-position, only if :literal:`savemap` is set. [#f6]_

The *mtable* has also the computed column :literal:`ename`, which returns the element of the sequence corresponding to the row.


Dynamical tracking
------------------

:numref:`fig track trkslc` presents the scheme of the dynamical tracking through an element sliced with :literal:`nslice=3`. The actions :literal:`atentry` (index :literal:`-1` before the entry patches, index :literal:`-3` after the entry patches, i.e. at the beginning of the body), :literal:`atslice` (indexes :literal:`0..3` in the body), and :literal:`atexit` (index :literal:`-4` before the exit patches, i.e. at the end of the body, index :literal:`-2` after the exit patches) are reversed between the forward tracking (:literal:`dir=1` with increasing :math:`s`-position) and the backward tracking (:literal:`dir=-1` with decreasing :math:`s`-position). By default, the action :literal:`atsave` is attached to the exit (index :literal:`-2`) and the action :literal:`ataper` to the end of the body (index :literal:`-4`, in the frame of the element), and hence they are also both reversed in the backward tracking. A marker has a single step, its exit (index :literal:`-2`), see :ref:`slice selectors <sec.track.slcsel>`.

.. _fig track trkslc:

.. figure:: fig/dyna-trck-slice-crop.png
    :align: center
    :figwidth: 98%

    Dynamical tracking with slices. 

Slicing
"""""""

The slicing can take three different forms:

    *	 A *number* of the form :expr:`nslice=N` that specifies the number of slices with indexes :math:`0`..:math:`N`. This defines a uniform slicing with slice length :math:`l_{\text{slice}} = l_{\text{elem}}/N`.

    *	 An *iterable* of the form :literal:`nslice={lw_1,lw_2,..,lw_N}` with :math:`\sum_i lw_i=1` that specifies the fraction of length of each slice with indexes :math:`0` .. :math:`N` where :math:`N`\ =\ :literal:`#nslice`. This defines a non-uniform slicing with a slice length of :math:`l_i = lw_i\times l_{\text{elem}}`.

    *	 A *callable* :literal:`(elm, mflw, lw)` returning one of the two previous forms of slicing. The arguments are in order, the current element, the tracked map flow, and the length weight of the step, which should allow to return a user-defined element-specific slicing.


The surrounding :math:`P` and :math:`P^{-1}` maps represent the patches applied around the body of the element to change the frames, after the :literal:`atentry` and before the :literal:`atexit` actions:

    *	 The misalignment of the element to move from the *global frame* to the *element frame* if the command attribute :literal:`misalign` is set to :const:`true` and the element has alignment errors.

    *	 The tilt of the element to move from the element frame to the *tilted frame* if the element attribute :literal:`tilt` is non-zero. The :literal:`atslice` actions take place in this frame.

The *map frame* is specific to some maps while tracking through the body of the element. In principle, the map frame is not visible to the user, only to the integrator. For example, a quadrupole with both :literal:`k1` and :literal:`k1s` defined will have a *map frame* tilted by the angle :math:`\alpha=-\frac{1}{2}\tan^{-1}\frac{k1s}{k1}` attached to its thick map, i.e. the focusing matrix handling only :math:`\tilde{k}_1 = \sqrt{k1^2+k1s^2}`, but not to its thin map, i.e. the kick from all multipoles (minus :literal:`k1` and :literal:`k1s`) expressed in the *tilted frame*\ , during the integration steps.

Slice selectors
"""""""""""""""

The attributes :literal:`save` and :literal:`aper` accept the names of the slice selectors described in :ref:`Slice selectors <sec.track.slcsel>` of the chapter :doc:`Integrators <mad_phy_integrators>`, and the attributes :literal:`savesel` and :literal:`apersel` any predicate :literal:`(elm, mflw, lw, islc)`.

Sub-elements
""""""""""""

The :var:`track` command takes sub-elements into account. In this case, the slicing specification is taken between sub-elements, e.g. 3 slices with 2 sub-elements gives a final count of 9 slices. It is possible to adjust the number of slices between sub-elements with the third form of slicing specifier, i.e. by using a callable where the length weight argument is between the current (or the end of the element) and the last sub-elements (or the start of the element).

Particles status
""""""""""""""""

The :var:`track` command initializes the map flow with particles or damaps or both, depending on the attributes :var:`X0` and :literal:`mapdef`. The :literal:`status` attribute of each particle or damap will be set to one of :literal:`"Xset"`, :literal:`"Mset"`, and :literal:`"Aset"` to track the origin of its initialization: coordinates, damap, or normalizing damap (normal form or beta block). After the tracking, some particles or damaps may have the status :literal:`"lost"` and their number being recorded in the counter :literal:`lost` from TFS table header. Other commands like :var:`cofind` or :var:`twiss` may add extra tags to the status value, like :literal:`"stable"`, :literal:`"unstable"` and :literal:`"singular"`.

.. _sec.track.verif:

Verified properties
"""""""""""""""""""

The following properties of :var:`track` were checked on the ring of 20 cells of 9 m of the :ref:`Optics <sec.optics.verif>` (quadrupoles of 0.5 m, :math:`k_1=\pm 0.6`, sector bends of 2 m and :math:`\pi/20`, drifts of 1 m), with or without sextupoles of 0.5 m, 0.25 m after the quadrupoles (:math:`k_2` after the focusing, :math:`-k_2` after the defocusing ones), for a proton of 2 GeV, at :math:`(x, p_x, y, p_y, t, p_t) = (2\cdot 10^{-3}, -10^{-4}, 10^{-3}, 5\cdot 10^{-5}, 10^{-3}, 10^{-4})`, against references independent of the tracking where possible:

- **Particles and damaps:** the constant part of a damap of order 1 equals the particle tracked from the same coordinates bit for bit. The compiled maps (:literal:`cmap=true`, used for the damaps only) and the maps of Lua give bit-identical damaps, with the JIT compiler on and off, since the C++ maps follow the order of the operations of Lua without fused multiply-add and the squares of Lua are products. This holds for a line of quadrupoles (with skew, sextupole and dipole components, and fringe fields), sector and rectangular bends with fringe fields, a sextupole, an octupole, a multipole, a solenoid, an RF cavity with Bessel terms, a separator and a kicker, tracked with positrons and protons of 2 GeV in both directions, for the RF cavities, thin and thick, with Bessel terms and multipoles, for :literal:`sdir` :math:`=\pm1` and both charges, and for the electrostatic separators with knobs on :literal:`ex`, :literal:`ey`, :literal:`exl`, :literal:`eyl` or :literal:`l` (also with a zero nominal field), whose derivatives with respect to the knobs agree with finite differences of order 4 to :math:`3\times 10^{-12}`. With the sextupoles (:math:`k_2=1`), the Jacobian of the one-turn map agrees with the finite differences of order 4 of the particles to :math:`9.3\cdot 10^{-9}` for the step :math:`10^{-4}` and :math:`9.1\cdot 10^{-5}` for :math:`10^{-3}`, i.e. as the fourth power of the step (largest absolute difference of the elements).
- **Reversibility:** 10 turns forward and then 10 turns backward (:literal:`dir=-1`) from the final coordinates return to the initial coordinates to :math:`4.5\cdot 10^{-15}`, with the sextupoles (:math:`k_2=1`).
- **Long-term tracking:** over :math:`5\cdot 10^4` turns at :math:`x=10^{-3}`, the Courant-Snyder invariant of the linear optics oscillates by :math:`\pm 1.2\cdot 10^{-4}` without sextupoles and by :math:`\pm 0.9\%` with :math:`k_2=2`. This comes from the nonlinearities of the exact drifts and bends, and of the sextupoles. There is no secular drift, as expected from symplectic maps: the means over the first and the last 5000 turns differ by :math:`3.0\cdot 10^{-8}` and :math:`2.5\cdot 10^{-6}`.
- **Total path:** the column :literal:`t` of :literal:`totalpath=true` (i.e. :math:`cT`) and the local path :math:`t` satisfy :math:`t + cT = s/\beta_0` at every row to :math:`2\cdot 10^{-13}` m (:math:`s/\beta_0` up to 204 m).
- **Slip factor:** the slip of the one-turn map along the closed orbit, :math:`R_{56} + R_{51}D_x + R_{52}D_{px}` (dispersion per :math:`p_t`), equals :math:`(C/\gamma_0^2 - I_1)/\beta_0^2` with the analytic :math:`I_1` of the bends to :math:`2.6\cdot 10^{-15}` (relative), i.e. :math:`-\eta C/\beta_0^2` with :math:`\eta` = :literal:`alfap` :math:`- 1/\gamma_0^2`.
- **Synchrotron tune:** with a thin cavity at the end of the ring (5 MV, :literal:`harmon=40`, :literal:`lag=0`), the tune :literal:`q3` of :var:`twiss` equals to :math:`10^{-15}` the eigentune of the analytic one-turn matrix multiplied by the analytic kick :math:`dp_t/dt = -(qV/P_0c)\,2\pi h\beta_0/C` (eigenvalues computed by numpy), i.e. :math:`|q_3| = 0.059531313330`, negative below the transition energy. The usual estimate with the slip alone, :math:`\cos 2\pi q_3 = 1 + R\,dp_t/dt/2`, gives :const:`0.059506`: the relative difference of :math:`4.2\cdot 10^{-4}` is the synchro-betatron coupling of the dispersion at the cavity.

See also the verifications of the maps in :ref:`Dynamic Maps <sec.dynmap.verif>`, of the optics in :ref:`Optics <sec.optics.verif>`, and the differences with MAD-X, MADX-PTC and PTC in :doc:`Differences with MAD-X and PTC <mad_phy_differences>`.

Examples
--------

The following example tracks two particles over three turns through a small FODO cell, saving the coordinates at the exit of all the elements including the implicit drifts (:expr:`observe=0`), then tracks a damap of order 2 over one turn and prints its matrix, i.e. the one-turn transfer matrix:

.. code-block:: lua

    local sequence, beam, track in MAD
    local quadrupole, sbend in MAD.element

    local qf = quadrupole 'qf' { l=1, k1= 0.3 }
    local qd = quadrupole 'qd' { l=1, k1=-0.3 }
    local seq = sequence 'fodo' { l=10, refer='entry',
      qf {at=0}, sbend 'b1' {at=2, l=2, angle=0.1},
      qd {at=5}, sbend 'b2' {at=7, l=2, angle=0.1},
    }
    seq.beam = beam { particle='proton', energy=450 }

    local mtbl = track { sequence=seq, X0={ {x=1e-3}, {y=1e-3} },
                         nturn=3, observe=0 }
    print(#mtbl, mtbl.lost) -- 60 0, i.e. 3 turns x 10 rows x 2 particles
    mtbl:print{'name','s','id','turn','x','px','y','py'}

    local _, mflw = track { sequence=seq, mapdef=2 }
    mflw[1]:get1():print('M')

.. rubric:: Footnotes

.. [#f1] MAD-NG implements only two tracking codes denominated the *geometric* and the *dynamic* tracking.
.. [#f2] Initial coordinates :var:`X0` may override it by providing per particle or damap beam.
.. [#f3] The maps and the schemes used by each kind of element are described in the chapter :doc:`Integrators <mad_phy_integrators>`.
.. [#f4] The output of mtable in TFS files can be fully customized by the user.
.. [#f5] This field is not saved in the TFS table by default.
.. [#f6] Fields and columns starting with two underscores are protected data and never saved to TFS files.
