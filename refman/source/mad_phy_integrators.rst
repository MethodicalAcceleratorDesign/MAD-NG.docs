Integrators
===========
.. _ch.phy.intrg:

The commands :doc:`survey <mad_cmd_survey>` and :doc:`track <mad_cmd_track>` (and hence :doc:`cofind <mad_cmd_cofind>` and :doc:`twiss <mad_cmd_twiss>`) integrate the body of each element by slices, each slice being integrated by a *scheme* that composes the *thick* map of the element (e.g. a drift, an exact bend, a thick quadrupole, see :doc:`Dynamic Maps <mad_phy_dynmap>`) with its *thin* map (the kick of the multipoles not included in the thick map). The patches around the body (misalignment, tilt) and the fringe fields are applied outside the integration, see the figure of the dynamical tracking in :doc:`track <mad_cmd_track>`.

The integration is controlled by three attributes of the commands, which can be overridden per element by the element attributes of the same names (default: :const:`false`, i.e. the value of the command is used):

**model**
	A *string* specifying the integration model, :literal:`'TKT'` (thick-kick-thick) or :literal:`'DKD'` (drift-kick-drift). The model :literal:`'TKT'` uses the thick maps of the elements that have one (bending magnets, quadrupoles, solenoids), while the model :literal:`'DKD'` uses exact drifts (straight or curved) and puts all the fields in the kicks. (default of :var:`track`: :literal:`'TKT'`).

**method**
	A *number* :math:`1 \leq n \leq 8` specifying the order of the scheme, where odd orders are rounded up to the next even order, or a *string* naming a scheme among :literal:`'simple'`, :literal:`'collim'`, :literal:`'teapot2'`, :literal:`'teapot3'` and :literal:`'teapot4'`. (default of :var:`track`: :const:`2`).

**nslice**
	A *number*, an *iterable* of length weights or a *callable* specifying the slicing of the elements, see :ref:`Slices <sec.phy.intrg.slc>`. (default of :var:`track` and :var:`survey`: :const:`1`).

Schemes
-------

A scheme integrates one slice of length :math:`l` by a symmetric sequence of thick maps of lengths :math:`d_i l` and kicks of strengths :math:`k_i l` with :math:`\sum d_i = \sum k_i = 1`, which keeps the symplecticity of the maps and gives the order of the scheme. The schemes available are:

**Yoshida**
	The symmetric compositions of H. Yoshida (1990) selected by the order :literal:`method`: :const:`2` (1 kick, 2 thick maps, i.e. the classical drift-kick-drift), :const:`4` (3 kicks, solution A), :const:`6` (7 kicks, solution A) and :const:`8` (15 kicks, solution D). These schemes are used by the models :literal:`'DKD'` and :literal:`'TKT'`. The name :literal:`'simple'` is the scheme of order :const:`2`.

**Gauss-Legendre kicks**
	The scheme of the thick RF elements (:var:`rfcavity`, :var:`crabcavity`, :var:`rfmultipole`): the Yoshida composition of the order :literal:`method`, where each sub-step applies its kick as :math:`N` kicks at the nodes of the Gauss-Legendre quadrature of the sub-step (M. Abramowitz and I. Stegun, 25.4.29). The kicks of a field running along the body, i.e. the RF phase :math:`\theta = 2\pi f l w/(\beta c)` of the slice, are then integrated exactly to the degree :math:`2N-1` per sub-step, while the coupling of the kicks with the drifts keeps the order of the method. The number :math:`N` of kicks is chosen for an error of quadrature at the rounding, see :ref:`Accuracy in the RF elements <sec.intrg.rf>`, and the number of slices is never changed. The option :literal:`nocavglk` of :doc:`MAD <mad_prg_mad>` selects the Yoshida kicks (:math:`N=1`, as PTC).

**Boole**
	The Newton-Cotes (Boole's rule) schemes with kicks at both ends of the thick maps, i.e. kick-thick-kick, with the weights of the quadratures of orders :const:`2` to :const:`12` (M. Abramowitz and I. Stegun, 25.4), kept in the module for the integrators of the users, the elements using the Yoshida schemes (electrostatic separator) or a thin lens (generic map). The name :literal:`'collim'` is the scheme of order :const:`2`, i.e. two half kicks at the ends of the slice. The weights give the order of the quadrature of the kicks, not the order of the splitting: all the steps being positive, the theorem of Sheng and Suzuki limits the splitting to the order 2. Hence a field in the kicks converges as :math:`1/\text{nslice}^2` for every method, the higher methods only reducing the constant.

**Teapot**
	The schemes of the TEAPOT code (H. Burkhardt et al., IPAC 2013) with :const:`2`, :const:`3` and :const:`4` equally spaced kicks per slice, named :literal:`'teapot2'`, :literal:`'teapot3'` and :literal:`'teapot4'`, where the outer thick maps are shorter than the inner ones (e.g. :math:`1/6, 4/6, 1/6` for :literal:`'teapot2'`). They are of order 2 with a smaller constant than the method 2, i.e. the error on the positions is :math:`n^2-1` = 3, 8 and 15 times smaller with :math:`n` kicks for :literal:`'teapot2'`, :literal:`'teapot3'` and :literal:`'teapot4'`, and the leading error on the momenta cancels. On the sextupole below with one slice, the errors on :math:`x` are :math:`6.4\cdot 10^{-7}` (2), :math:`2.1\cdot 10^{-7}`, :math:`7.9\cdot 10^{-8}` and :math:`4.2\cdot 10^{-8}`, and the errors on :math:`p_x` are :math:`5.2\cdot 10^{-6}` (2), :math:`1.0\cdot 10^{-8}`, :math:`3.8\cdot 10^{-9}` and :math:`2.0\cdot 10^{-9}`.

The observed orders were measured on a thick sextupole of 0.5 m with :math:`k_2=20` (model :literal:`'DKD'`, proton of 10 GeV at :math:`x=10^{-2}`, :math:`y=-5\cdot 10^{-3}`, :math:`p_t=10^{-2}`) against the integration of the Lorentz force (see :ref:`Verification <sec.dynmap.verif>` in :doc:`Dynamic Maps <mad_phy_dynmap>`), from 1 to 16 slices. The schemes of Yoshida give the orders 2.0, 4.0, 6.0 and 7.8 for the methods 2, 4, 6 and 8, the last one down to the rounding (:math:`1.4\cdot 10^{-16}` with 4 slices). The schemes of Teapot and :literal:`'collim'` give the order 2.0.

The elements without thick map or without kick use single step schemes: a single kick (thin elements and patches), or one thick map per slice (drifts, bending magnets without multipoles in the model :literal:`'TKT'`, also of weak or zero field, elements without field).

The schemes and the maps used by each kind of element, i.e. the choice of the model, of the order and of the thick maps, are described in :ref:`Elements <sec.dynmap.elements>` of the chapter :doc:`Dynamic Maps <mad_phy_dynmap>`.

.. _sec.intrg.minorder:

Minimum order
-------------

A numerical order given by the command is raised per element when the splitting drift-kick (or thick map-kick) of order 2 is not accurate enough, see the attribute :literal:`method` of :doc:`track <mad_cmd_track>` for the full rule. A method of the element or a named method is kept, and the number of slices is never changed. The criteria follow the error theory of the splitting, never a minimum by kind of element, while their bounds (1 mrad, :math:`3\cdot 10^{-5}`, the reference amplitude 1 mm of the local gradient) are fixed values:

.. list-table::
   :header-rows: 1
   :widths: 36 24 40

   * - Elements and condition
     - Minimum order
     - Error law (parameter per slice)
   * - Kicks with a gradient or a higher multipole: multipolar magnets, combined function bends, multipoles around an exact map, wire, AC quadrupole (not a quadrupole of model :literal:`'DKD'` without higher multipole, which keeps the method)
     - 4
     - Linear optics in the body: :math:`\beta` quadratic, :math:`D` linear in :math:`s`, integrands of degree 2 and 3 exact at the order 4; order 2: :math:`l^2(\beta D)''/(24\,\beta D)`
   * - Phase of the local gradient of the kicks plus the focusing of the exact map (quadrupole :math:`k_1`, solenoid :math:`(k_s/2)^2`)
     - first of 2, 4, 6, 8 with :math:`\phi \leq` 0.02, 0.18, 0.5, 0.7
     - :math:`\phi = \sqrt{|G|\,l}\,w`, error of the linear map of a slice :math:`3\cdot 10^{-5}` at the bounds
   * - :math:`\phi > 0.7`
     - 8 and a warning
     - The splitting does not converge, the warning recommends :math:`\text{nslice}=\lceil\sqrt{|G|\,l}/0.7\rceil` for the element
   * - Dipole kick above 1 mrad per slice (straight elements, wiggler poles, AC dipole)
     - 6
     - Path length: :math:`\theta^2l/12` at order 2, :math:`0.04\,\theta^4l` at order 4
   * - :literal:`k0`, :literal:`k0s` of a quadrupole with gradient (exact map), without angle, or with angle and a straight field
     - first of 2 (with the kicks at the nodes of Simpson), 4, 6, 8 with an estimate below :math:`3\cdot 10^{-5}` for the element, else the best one and a warning
     - :math:`\theta^2` times a coefficient of :math:`u=|k_1|l^2`, of the slices and of the method, in closed form, see :ref:`Quadrupole with a dipole field <sec.dynmap.quadk0>`
   * - Thick RF elements
     - kept (multipoles: rules above on :math:`k_n/(P_0c)`, crab cavity: dipole kick)
     - Coupling of the drifts and the kicks with the slip :math:`1/(\beta\gamma)^2`, the RF phase being integrated by the Gauss-Legendre kicks

The errors measured for one slice and protons, against the order 8 with many slices, are:

.. list-table::
   :header-rows: 1
   :widths: 52 14 34

   * - Case
     - Order
     - Error
   * - sextupole of 1 m, :math:`k_2=0.01`, :math:`x=1` mm, relative to its kick on :math:`p_x`
     - 2
     - :math:`1.7\cdot 10^{-6}`
   * -
     - 4
     - :math:`1.3\cdot 10^{-11}`
   * - quadrupole of 1 m, :math:`k_1=0.1`, :math:`k_2=1`, 1 mm
     - 2
     - :math:`6.1\cdot 10^{-9}` (1.3% of the sextupole kick)
   * -
     - 6
     - :math:`4.8\cdot 10^{-14}`
   * - :var:`sbend` of 2 m, angle 0.1, :math:`k_1=0.05`, 1 mm
     - 4
     - :math:`5.4\cdot 10^{-7}`
   * -
     - 6
     - :math:`6.2\cdot 10^{-9}`
   * - LHC dipole of 14.3 m, :math:`k_1=0.01` (:math:`\phi=1.43`), 1 mm
     - 8
     - :math:`2.0\cdot 10^{-4}` (with the warning)
   * - :var:`hkicker` of 1 m, :math:`\theta=10^{-3}`
     - 2
     - :math:`8.4\cdot 10^{-8}`
   * -
     - 4
     - :math:`4.2\cdot 10^{-14}`
   * - :var:`hkicker` of 1 m, :math:`\theta=2\cdot 10^{-3}`
     - 6
     - :math:`2.9\cdot 10^{-16}`
   * - :math:`R_{12}` of a quadrupole, :math:`l=1`, :math:`k_1=10^{-6}`, :math:`\theta=10^{-2}`
     - 2
     - :math:`1.25\cdot 10^{-5}`
   * -
     - 4
     - :math:`1.84\cdot 10^{-10}`
   * - largest :math:`|\Delta R|`, quadrupole :math:`l=1`, :math:`k_1=0.5`, :math:`\theta=10^{-2}`
     - 2
     - :math:`7.3\cdot 10^{-6}`
   * -
     - 4
     - :math:`6.6\cdot 10^{-7}`
   * - same, :math:`k_1=-0.5`
     - 2
     - :math:`2.1\cdot 10^{-5}`
   * -
     - 4
     - :math:`1.4\cdot 10^{-6}`

The consequence on the optics is visible in a ring of 10 FODO cells with sextupoles of 0.5 m (:math:`k_2` = 4 and -6, one slice): :math:`dq_1` is 46.15738 at the order 2, 46.2043161 at the order 4, and 46.2043163 at the orders 6 and 8, and at the order 8 with 16 slices. In a wiggler of 1 m with 10 poles of 2 mrad, the path length is :math:`3.75\cdot 10^{-7}` m at the order 2 and :math:`1.3333\cdot 10^{-7}` m at the order 6.

The :var:`survey` command uses one exact geometric map per slice (straight or curved), a single rotation for thin bending elements (e.g. a :var:`multipole` with an :literal:`angle`), and a single step for the patches, see :doc:`Geometric Maps <mad_phy_geomap>`.

.. _sec.phy.intrg.slc:

Slices
------

The three forms of slicing (number, length weights, callable) are described in the commands :doc:`survey <mad_cmd_survey>` and :doc:`track <mad_cmd_track>`. The slicing of an element is given by its attribute :literal:`nslice` if it is set, otherwise by the attribute :literal:`nslice` of the command, and an element :literal:`nslice` given as a number is raised to the number of slices of the command (the length of its *iterable*, or :const:`1` for a *callable*), i.e. the command sets the minimum number of slices of all the elements. A function given to the attribute :literal:`nslice` of an element is a deferred expression called with the element only, e.g. :expr:`nslice=\\e -> ...`, which returns a number or a list of weights (or a generator), while the *callable* :literal:`nslice` of a command is the generator called as :literal:`slc(elm, mflw, lw)`, which returns a number or a list of weights.

The sub-elements and the indexes of the slices (:literal:`0..nsl` for the body, :literal:`-1`, :literal:`-3`, :literal:`-4`, :literal:`-2` for the entry, the beginning, the end and the exit) are described with the dynamical tracking in :doc:`track <mad_cmd_track>`.

Slice selectors
---------------
.. _sec.track.slcsel:

Each slice selector of the module :literal:`MAD.symint.slcsel` exists in two forms, which select the slice indexes where an action takes place (:literal:`nsl` is the number of slices of the element):

- **string:** its name, e.g. :expr:`save='atbody'`, for the attributes :literal:`save` of :doc:`survey <mad_cmd_survey>`, :doc:`track <mad_cmd_track>`, :doc:`cofind <mad_cmd_cofind>` and :doc:`twiss <mad_cmd_twiss>`, and :literal:`aper` of the last three. The value :const:`true` of :literal:`save` is :literal:`'atexit'`, the value :const:`true` of :literal:`aper` is :literal:`'atend'` (and the exit of the markers), and :const:`false` disables the saving or the checks; an unknown name raises an error. E.g. on a ring of 16 elements with :literal:`nslice=3`, :expr:`save='atbody'` and :expr:`savesel=slcsel.atbody` give the same 34 rows in :var:`survey` and :var:`twiss`, and :expr:`save=true` gives 18 rows (exits).
- **function:** the predicate :literal:`slcsel.name(elm, mflw, lw, islc)`, e.g. :expr:`savesel=MAD.symint.slcsel.atbody`, for the attributes :literal:`savesel` (the four commands) and :literal:`apersel` (all but :var:`survey`), which replace :literal:`save` and :literal:`aper`, and for the actions (see below). The predicates can be combined with :literal:`ochain` and :literal:`achain`, or written by the user. The commands call them once without element (:literal:`elm=nil`, :literal:`mflw.nsl=2`) at each kind of index to know which of the actions at the entry (:literal:`-1`, :literal:`-3`), at the exit (:literal:`-2`, :literal:`-4`) and at the slices they must install, hence a user predicate must accept :literal:`elm=nil`.

The selectors are:

======================  ======================================================================
Selector                Slice indexes selected
======================  ======================================================================
:literal:`atentry`      :literal:`-1`, entry (before the entry patches)
:literal:`atbegin`      :literal:`-3`, beginning of the body (after the entry patches)
:literal:`atfirst`      :literal:`0`, first slice
:literal:`atmid`        :literal:`ceil(nsl/2)`, middle slice
:literal:`atlast`       :literal:`nsl`, last slice
:literal:`atend`        :literal:`-4`, end of the body (before the exit patches)
:literal:`atexit`       :literal:`-2`, exit (after the exit patches)
:literal:`atenbeex`     :literal:`-1, -3, -4, -2`, entry, beginning, end and exit
:literal:`atentex`      :literal:`-1, -2`, entry and exit
:literal:`atpatch`      :literal:`-3, -4`, beginning and end
:literal:`atslice`      :literal:`0..nsl`, all slices
:literal:`atslicel`     :literal:`1..nsl`, all slices but the first
:literal:`atslicer`     :literal:`0..nsl-1`, all slices but the last
:literal:`atcore`       :literal:`1..nsl-1`, inner slices
:literal:`atbody`       :literal:`1..nsl-1`, inner slices, or the slice :literal:`1` (:literal:`0` backward) if :literal:`nsl=1`
:literal:`atborder`     :literal:`0, nsl`, first and last slices
:literal:`atfront`      :literal:`-1, -3`, entry and beginning
:literal:`atback`       :literal:`-4, -2`, end and exit
:literal:`atfull`       :literal:`0..nsl, -2`, all slices and exit
:literal:`atstd`        :literal:`1..nsl-1, -2`, inner slices and exit
:literal:`atstd1`       as :literal:`atbody`, and exit
:literal:`atbound`      :literal:`-4..0, nsl`, entry, beginning, end, exit, first and last slices
:literal:`atsample`     as :literal:`atbound`, and the middle slice
:literal:`atall`        all indexes
:literal:`atnone`       no index
======================  ======================================================================

A marker has a single step, its exit (index :literal:`-2`), without slice, tilt or misalignment: only the action :literal:`atexit` is called, and it gives one row whatever the selector of :literal:`save`, while a predicate :literal:`savesel` saves it if it accepts the element at one of the indexes :literal:`-2`, :literal:`-1`, :literal:`0`, :literal:`1`, :literal:`-3` or :literal:`-4`. The multipoles without strength (:literal:`knl`, :literal:`ksl`, :literal:`dknl`, :literal:`dksl`, :literal:`ksi` and :literal:`angle` all zero) and the :var:`nllens` and :var:`beambeam` elements not enabled (default) are markers. The commands :var:`survey` and :var:`track` use the same steps for all the elements, hence their *mtables* have the same rows for the same selectors, e.g. with :expr:`nslice=3` the selectors :literal:`atentry`, :literal:`atexit`, :literal:`atmid`, :literal:`atbody`, :literal:`atslice`, :literal:`atbound` and :literal:`atall` give 1, 1, 1, 2, 4, 6, 8 rows for a thick quadrupole, 1, 1, 1, 1, 2, 6, 6 rows for a thin multipole or a monitor, and 1 row for a marker.

The selectors are predicates :literal:`(elm, mflw, lw, islc)` and can be combined with the functions :literal:`ochain` and :literal:`achain` to build user-defined selectors for the attributes :literal:`savesel` and :literal:`apersel` of the commands. They also restrict the actions of the commands, which are called at all the indexes: e.g. :expr:`atslice = \\e,m,w,i -> slcsel.atmid(e,m,w,i) and f(e,m,w,i)` calls :literal:`f` only at the middle slice, i.e. the index :const:`2` of a quadrupole with :literal:`nslice=4` and the index :const:`1` of the implicit drifts (one slice), and :literal:`atborder` at the indexes :const:`0` and :const:`4` of the quadrupole and :const:`0` and :const:`1` of the drifts. The helper :literal:`actionat(act, sel)` builds the same action for the field :literal:`act` of the map flow, i.e. :literal:`mflw[act]` (used by :var:`track` for :literal:`atsave` and :literal:`ataper`), not for an attribute of the command.

Examples
--------

The following example saves the slices of a quadrupole sliced in 4, then only its middle slice with 3 slices, the markers :literal:`$start` and :literal:`$end` having one row each:

.. code-block:: mad

    local sequence, beam, track in MAD
    local quadrupole in MAD.element
    local atmid in MAD.symint.slcsel
    local seq = sequence 'line' { l=3, refer='entry',
      quadrupole 'q' { at=0, l=1, k1=0.5 } }
    seq.beam = beam { particle='proton', energy=1 }
    local t = track { sequence=seq, X0={x=1e-3}, nslice=4, save='atslice',
                      observe=0 }                 -- observe all elements
    print(t[2].name, t[2].slc, t[4].slc, t.s[4])  -- q 0 2 0.5 (t[1]: $start)
    local t = track { sequence=seq, X0={x=1e-3}, nslice=3, savesel=atmid,
                      observe=0 }
    print(#t, t[2].slc, t.s[2])                   -- 4 2 0.66666666666667
                  -- ($start, q, the next implicit drift, $end: one marker row)

The following example compares the kick of a thick sextupole tracked with the schemes of order 2 and 4 and the TEAPOT scheme with 3 kicks:

.. code-block:: mad

    local sequence, beam, track in MAD
    local sextupole in MAD.element
    local printf in MAD.utility
    local seq = sequence 'line' { l=1, refer='entry',
      sextupole 's' { at=0, l=1, k2=50 } }
    seq.beam = beam { particle='proton', energy=1 }
    for _,m in ipairs{2, 4, 'teapot3'} do
      seq.s.method = m
      local t = track { sequence=seq, X0={x=1e-2} }
      printf("%-8s % .10e\n", m, t.px[#t])
    end                       -- 2        -2.5000000000e-03
                              -- 4        -2.2190928179e-03
                              -- teapot3  -2.3027115536e-03

.. _sec.intrg.rf:

Accuracy in the RF elements
---------------------------

The number :math:`N` of kicks per sub-step is the smallest number of nodes of the quadrature whose error of quadrature of :math:`e^{i\theta s}`, computed exactly, times a bound of the kick :math:`|q|(|V| + \sum|k_n|+|k_{sn}|)/(P_0c)` is below :math:`10^{-16}` on :math:`p_t`, and :math:`N=1` is the Yoshida scheme (same coefficients, bitwise), e.g. for a cavity with :literal:`no_cavity_totalpath=true` (no phase).

The following table gives the largest error of the coordinates at the exit of one slice of a cavity of 10 MV/m at 400 MHz, :literal:`lag=0.1`, for the reference proton, the length of the cavity in wavelengths :math:`\beta\lambda` and the method. The reference is an integration of the longitudinal equations of motion independent of MAD-NG (Runge-Kutta of order 4, 4000 steps), which the order 8 with 256 slices reproduces to :math:`1.4\cdot 10^{-14}` (relative) on :math:`p_t`:

.. list-table::
   :header-rows: 1

   * - Proton
     - Length
     - Method
     - Gauss-Legendre kicks
     - Yoshida kicks (:literal:`nocavglk`)
   * - 450 GeV
     - 0.5 :math:`\beta\lambda`
     - 6
     - 3e-16
     - 1.4e-9
   * - 
     - 1.46 :math:`\beta\lambda`
     - 6
     - 2e-16
     - 1.3e-6
   * - 1 GeV kinetic
     - 1/16 :math:`\beta\lambda`
     - 2
     - 2.0e-11
     - 9.1e-7
   * - 
     - 
     - 6
     - 2.7e-16
     - 1.8e-13
   * - 
     - 0.5 :math:`\beta\lambda`
     - 2
     - 8.6e-10
     - 4.1e-4
   * - 
     - 
     - 6
     - 1.0e-10
     - 3.5e-7
   * - 
     - 1.46 :math:`\beta\lambda`
     - 2
     - 7.3e-9
     - 4.0e-3
   * - 
     - 
     - 4
     - 1.3e-9
     - 5.3e-3
   * - 
     - 
     - 6
     - 7.7e-10
     - 3.1e-4
   * - 50 MeV kinetic
     - 0.5 :math:`\beta\lambda`
     - 6
     - 4.2e-9
     - 1.8e-6
   * - 
     - 1.46 :math:`\beta\lambda`
     - 2
     - 8.1e-7
     - 1.2e-2
   * - 
     - 
     - 4
     - 2.5e-7
     - 3.1e-2
   * - 
     - 
     - 6
     - 5.6e-8
     - 3.7e-3

The remaining error is the coupling of the energy and the time, of the order of the method (the method is kept, see :literal:`method` of :doc:`track <mad_cmd_track>`), e.g. :math:`1.9\cdot 10^{-10}` for the method 6 with 4 slices at 50 MeV and 1.46 :math:`\beta\lambda`. One slice gives the transit time factor :math:`\sin\theta/\theta` = :const:`0.40881` of a cavity of 1 m at 200 MHz for protons of 10 GeV. The cost of a thick cavity grows with the number :math:`N` of kicks, and nothing changes for the thin cavities.

Advanced: Runge-Kutta integrators
---------------------------------

The module :literal:`MAD.rkint` provides explicit Runge-Kutta integrators, which are not symplectic and serve as references, e.g. to check a map or to integrate a field given by its equations of motion, by refining the number of steps:

.. function:: rkint.rk4(rhs, s, z, h)
              rkint.rk6(rhs, s, z, h)
              rkint.rk8(rhs, s, z, h)

   Return the state at :math:`s+h` integrated by one step of length :var:`h` from the state :var:`z` at :var:`s`, where :literal:`rhs(s, z)` returns the derivative :math:`dz/ds`. The schemes are the classical scheme of order 4, the scheme of Butcher of order 6 (seven stages) and the scheme of Cooper-Verner of order 8 (eleven stages). The state and its derivative can be of any type supporting the addition and the multiplication by a scalar, e.g. *numbers*, *vectors* or *damaps*, and each result of :literal:`rhs` must remain valid until the end of the step.

.. function:: rkint.integrate(rhs, s0, s1, z, [opt])

   Return the state at :var:`s1` integrated from the state :var:`z` at :var:`s0` with :literal:`opt.nstep` equal steps (default: :const:`1`) of the scheme of order :literal:`opt.order` (:const:`4`, :const:`6` or :const:`8`, default: :const:`4`). An invalid order or number of steps raises an error.

.. function:: rkint.body(rhs, [opt])

   Return a scheme with the calling convention of the schemes of :literal:`MAD.symint` that integrates the body of an element with the derivative :literal:`rhs(elm, u, z, beam)` with respect to the normalized position :math:`u\in[0,1]` in the element (:math:`u=s/l`, i.e. :literal:`rhs` includes the length of the element and its sign conventions), using :literal:`opt.order` as for :literal:`integrate`. The derivative receives the coordinates :math:`(x, p_x, y, p_y, t, p_t)` of each particle in a *vector* (each damap as it is) and the beam of the particle. The scheme can be installed in a named slot of the schemes of :literal:`MAD.symint`, e.g. :expr:`symint.DKD.rk4 = rkint.body(rhs)`, and selected by the attributes :literal:`model` and :literal:`method` of :var:`track` (or of the element), with :literal:`cmap=false` and the radiation off (an error is raised otherwise). Only the body of the element is integrated: the patches, the fringe fields and the actions at the slices follow the regular tracking, and the repeated slices (:literal:`redo`) are not supported.

The following example integrates a harmonic oscillator over a quarter of period with 10 steps of each order and prints the errors versus the exact solution :math:`(0,-1)`, then integrates the body of a drift with the exact equations of motion by a scheme installed in the slot :literal:`rk4` of the schemes :literal:`DKD`, which gives the exact drift of :var:`track` (the drift is linear in :math:`u`):

.. code-block:: mad

    local rkint, symint, sequence, beam, track, vector in MAD
    local drift in MAD.element
    local printf in MAD.utility
    local sqrt in math
    local rhs = \s,z -> vector{z[2], -z[1]}              -- harmonic oscillator
    for _,p in ipairs{4, 6, 8} do
      local z = rkint.integrate(rhs, 0, math.pi/2, vector{1,0}, {order=p, nstep=10})
      printf("%d %.1e %.1e\n", p, z[1], z[2]+1)
    end                                    -- 4 7.9e-06 1.0e-06
                                           -- 6 -1.5e-08 -2.4e-09
                                           -- 8 2.0e-12 2.9e-13
    local function drift_rhs (e, u, z, b)                -- dz/du of a drift
      local px, py, pt, _b = z[2], z[4], z[6], 1/b.beta
      local pz = sqrt(1 + 2*_b*pt + pt^2 - px^2 - py^2)
      return e.l*vector{px/pz, 0, py/pz, 0, _b - (_b+pt)/pz, 0}
    end
    local previous = symint.DKD.rk4
    symint.DKD.rk4 = rkint.body(drift_rhs, {order=4})
    local seq = sequence { l=2, refer='entry', drift 'd' { at=0, l=2 } }
    local bm  = beam { particle='proton', energy=2 }
    local X0  = { x=1e-3, px=2e-3, y=-1e-3, py=1e-3, t=0, pt=1e-2 }
    local _, m1 = track { sequence=seq, beam=bm, X0=X0, model='DKD', method='rk4',
                          cmap=false, save=false }
    local _, m2 = track { sequence=seq, beam=bm, X0=X0, save=false }
    symint.DKD.rk4 = previous
    printf("%.12e %.12e\n", m1[1].x, m2[1].x)  -- 4.955277715742e-03 4.955277715742e-03

The example :literal:`ex-rk-edge` of MAD-NG uses :literal:`rkint.integrate` with a damap as the state, which gives the map to the order of the damap without finite differences, to validate the hard-edge models of the bends from first principles alone. The field of a soft edge of width :math:`w` is built from the Maxwell equations, :math:`B_y = (b + kx)\,F(d/w)` on the midplane with :math:`F=(1+\tanh)/2` and :math:`d` the distance to the rotated pole face, the off-midplane terms coming from the scalar potential. The damap is then integrated through it with the Lorentz force (order 8, :math:`40\,l/w` steps), and the residual of each order of the map against the native element must vanish with :math:`w`:

- :literal:`wedge-law.mad` (5 s): the gradient in the wedge of a face rotated by :math:`e`, against the drift, the kick :math:`k\tan e\,(x^2-y^2)`, :math:`-2k\tan e\,xy` and the quadrupole of MAD-NG. The residuals of orders 1 and 2 vanish as :math:`w^2`, e.g. :const:`1.72e-4`, :const:`4.30e-5`, :const:`1.07e-5` for :math:`w = 0.02, 0.01, 0.005` at 10 degrees. With the small angle limit :math:`k e` of MAD8 and PTC, the residual of order 2 stays at :math:`2k(\tan e - e)`, i.e. :const:`3.6e-3`, :const:`0.108` and :const:`0.43` at 10, 30 and 45 degrees.
- :literal:`bend-edge.mad` (12 s): the entry of an :var:`sbend` with :literal:`angle`, :literal:`k1`, :literal:`e1` and :literal:`fint` :math:`= w/(4\,\text{hgap})`, straight frame before the face and curved frame after it, for the maps of C++ and of Lua, which are identical. The residual of order 1 vanishes as :math:`w^2` (:const:`2.64e-4`, :const:`6.64e-5` for :math:`k_1=-0.11`, :math:`e_1=30` degrees). The residual of order 2 vanishes as :math:`w` with :literal:`k1` (:const:`1.413e-3`, :const:`7.099e-4`), because the hard edge has no finite extent for the fringe of the gradient, and as :math:`w^2` without :literal:`k1`.

The file :literal:`README.md` of the example derives the field and the equations of motion, and lists variants: other profiles (Enge), the exit edge, :literal:`e2`, the :var:`rbend`, the order 3 (fringe of the quadrupole, terms in :math:`y^3`), :literal:`k1s`, or a measured field map.

Advanced: module
----------------

The module :literal:`MAD.symint` provides the schemes by order in the tables :literal:`DKD` and :literal:`TKT` (Yoshida, orders 1 to 8), :literal:`GLK` (Gauss-Legendre kicks, orders 1 to 8) and :literal:`KMK` (Boole, orders 1 to 12), indexed also by the names :literal:`simple`, :literal:`collim`, :literal:`teapot2`, :literal:`teapot3` and :literal:`teapot4`, the single step schemes :literal:`thinonly`, :literal:`driftonly` and :literal:`thickonly`, the selectors :literal:`slcsel`, their bits :literal:`slcbit` and :literal:`getslcbit`, and the helpers :literal:`get_slicing`, :literal:`actionat`, :literal:`action`, :literal:`redo` and :literal:`noredo`. A scheme is called as :literal:`integrate(elm, mflw, elw, thick, kick)`, where the maps :literal:`thick` and :literal:`kick` are called as :literal:`map(elm, mflw, slw, stp)` at each step and the action :literal:`mflw.atslice` after each slice. The functions :literal:`actionat(act, sel)` and :literal:`action(act)` build actions calling :literal:`mflw[act]` at the selected slices, and :literal:`redo` and :literal:`noredo` select the slices that are repeated (radiation with :literal:`'+'`).
