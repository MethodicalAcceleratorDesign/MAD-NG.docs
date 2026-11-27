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

**Boole**
	The Newton-Cotes (Boole's rule) schemes with kicks at both ends of the thick maps, i.e. kick-thick-kick, with the weights of the quadratures of orders :const:`2` to :const:`12` (M. Abramowitz and I. Stegun, 25.4), kept in the module for the integrators of the users, the elements using the Yoshida schemes (electrostatic separator) or a thin lens (generic map). The name :literal:`'collim'` is the scheme of order :const:`2`, i.e. two half kicks at the ends of the slice. The weights give the order of the quadrature of the kicks, not the order of the splitting: all the steps being positive, the theorem of Sheng and Suzuki limits the splitting to the order 2. Hence a field in the kicks converges as :math:`1/\text{nslice}^2` for every method, the higher methods only reducing the constant.

**Teapot**
	The schemes of the TEAPOT code (H. Burkhardt et al., IPAC 2013) with :const:`2`, :const:`3` and :const:`4` equally spaced kicks per slice, named :literal:`'teapot2'`, :literal:`'teapot3'` and :literal:`'teapot4'`, where the outer thick maps are shorter than the inner ones (e.g. :math:`1/6, 4/6, 1/6` for :literal:`'teapot2'`). They are of order 2 with a smaller constant than the method 2, e.g. 3.9, 10 and 20 times smaller for :literal:`'teapot2'`, :literal:`'teapot3'` and :literal:`'teapot4'` on a sextupole.

The observed orders were measured on a thick sextupole of 0.5 m with :math:`k_2=20` (model :literal:`'DKD'`, proton of 10 GeV at :math:`x=10^{-2}`, :math:`y=-5\cdot 10^{-3}`, :math:`p_t=10^{-2}`) against the integration of the Lorentz force (see :ref:`Verification <sec.dynmap.verif>` in :doc:`Dynamic Maps <mad_phy_dynmap>`), from 1 to 16 slices. The schemes of Yoshida give the orders 2.0, 4.0, 6.0 and 7.8 for the methods 2, 4, 6 and 8, the last one down to the rounding (:math:`1.4\cdot 10^{-16}` with 4 slices). The schemes of Teapot and :literal:`'collim'` give the order 2.0.

The elements without thick map or without kick use single step schemes: a single kick (thin elements and patches), or one thick map per slice (drifts, pure dipoles in the model :literal:`'TKT'`, elements without field).

Elements
--------

The scheme and the maps of an element depend on its kind, its attributes and the model. An element of zero length that defines a strength per unit length (e.g. :literal:`k1` of a quadrupole, :literal:`ks` of a solenoid) emits a warning:

**sbend**, **rbend**
	The model :literal:`'TKT'` uses the exact map of the bending magnet (curved for :var:`sbend`, straight for :var:`rbend` with :literal:`straight_field=true`) with the Yoshida scheme and the multipoles as kicks, or one thick map per slice if the element has only its dipole field. The model :literal:`'DKD'` uses the exact curved (resp. straight) drift and puts the dipole field and the multipoles in the kicks. If :literal:`k0` is too small or the curvature :math:`|h| < 10^{-6}`, the model :literal:`'DKD'` is used with a numerical order of at least :const:`4` (a named method is kept). With a quadrupole component, the gradient is integrated by the kicks of the Yoshida scheme and the numerical order of the command is raised according to :math:`\sqrt{|k_1 q|}\, l/\text{nslice}`, see the attribute :literal:`method` of :doc:`track <mad_cmd_track>`. A bending magnet requires a positive length (an error is raised otherwise). An :var:`sbend` with a zero :literal:`angle` is a straight magnet, and an :var:`rbend` without :literal:`straight_field` is tracked as an :var:`sbend` with the pole faces :literal:`e1+angle/2` and :literal:`e2+angle/2`.

	The curved drift of the model :literal:`'DKD'` of the :var:`sbend` is the exact polar drift between two radial planes (SPROT of PTC), and its kick is the field of the multipoles weighted by :math:`1+hx`, with the curved fields of PTC for the multipoles beyond the dipole. A line built by hand from drifts and thin multipoles reproduces it only for a pure dipole field, e.g. for protons of 10 GeV through an :var:`sbend` of length :math:`l=2` and angle :math:`\alpha=0.1` without fringe fields, with :literal:`method=2` (no negative drift) and :math:`N` slices of angle :math:`a=\alpha/N`, tracking a damap of order 3:

	- the line :literal:`drift(l/2N)`, :literal:`multipole{knl={a}, angle=a, lrad=l/N}`, :literal:`drift(l/2N)` per slice (the slicing of MAD-X) is another splitting along a polygonal reference: its map differs by :const:`4.2e-3` for :math:`N=1` and :const:`2.6e-4` for :math:`N=4` (as :math:`N^{-2}`), and its exit point differs by :const:`1.7e-3` m along the reference for :math:`N=1`;
	- the line :literal:`yrotation(-a/4)`, :literal:`drift(c)`, :literal:`yrotation(a/4)`, :literal:`multipole{knl={a}, angle=a, lrad=l/N}`, :literal:`yrotation(a/4)`, :literal:`drift(c)`, :literal:`yrotation(-a/4)` per slice, with the chord :math:`c = 2\rho\sin(a/4)` of a half slice, gives the map of the :var:`sbend` to :const:`3e-15` and the same survey, since the polar drift is exactly a rotation, a straight drift of the chord and a rotation, and the term :math:`-\text{knl}_1^2 x/\text{lrad}` of the thin bend is the weight :math:`1+hx` of the dipole field. Only the constant part of :math:`t` differs, by the difference of the reference path lengths, i.e. the arc minus the chords, :math:`2.09\cdot 10^{-4}/\beta` for :math:`N=1`;
	- with a gradient :math:`k_1=0.05`, no line of thin multipoles is equivalent, since the multipole weights only its dipole field by :math:`1+hx` and has straight fields: the orbits differ by :math:`10^{-8}` at :math:`x=2\cdot 10^{-3}` for :math:`N` from 16 to 64, i.e. these are two different magnets at the orders 2 and 3, not a difference of slicing.

**quadrupole**
	The model :literal:`'TKT'` uses the thick map of the quadrupole with the Yoshida scheme: normal (:literal:`k1`), skew (:literal:`k1` and :literal:`k1s` in the frame rotated by :math:`-\frac{1}{2}\tan^{-1}(k1s/k1)`) or combined function (with :literal:`angle` or :literal:`k0`). The model :literal:`'DKD'`, or a quadrupole without :literal:`k1`, :literal:`k1s` and :literal:`angle`, uses the straight drift and the kicks. A quadrupole with :literal:`angle` is tracked as a bending magnet in the model :literal:`'DKD'`, for :literal:`straight_field=true`, for :literal:`fastmap=false`, or for damaps of order :math:`> 2`.

**sextupole**, **octupole**, **decapole**, **dodecapole**
	The straight drift and the kicks with the Yoshida scheme, where an order :literal:`method` given by the command is raised to :const:`4` (the :literal:`method` of the element is kept), or a single kick for a zero length. With a non-zero :literal:`angle`, they are tracked as bending magnets.

**kicker**, **hkicker**, **vkicker**, **tkicker**
	The straight drift and the kicks with the Yoshida scheme.

**solenoid**
	The exact map of the solenoid (or the straight drift if :literal:`ks` is zero) with the Yoshida scheme and the multipoles as kicks. A solenoid of zero length with :literal:`lrad>0` is a thin solenoid in the model :literal:`'DKD'`, an error otherwise.

**rfcavity**, **crabcavity**
	The straight drift and the kicks of the RF field and of the multipoles with the Yoshida scheme, or a single kick for a zero length.

**elseparator**
	The exact thick map of the electrostatic separator with the Yoshida scheme and the multipoles as kicks, as the other thick elements, i.e. of the order of the method in the slices, one thick map per slice without multipoles, or a single kick for a zero length. E.g. for a separator of 0.5 m with :math:`e_x = 50` MV/m and a sextupole field :math:`k_2=20` (proton of 10 GeV at :math:`x=10^{-2}`, :math:`y=-5\cdot 10^{-3}`, :math:`p_t=10^{-2}`), the error against the integration of the Lorentz force is :const:`7.2e-6`, :const:`1.4e-7`, :const:`5.8e-10` and :const:`2.3e-11` with one slice of the methods 2, 4, 6 and 8, with the observed orders 2.0, 4.0, 6.0 and 8.0 down to the accuracy :const:`1.1e-14` of the reference.

**genmap**
	A thin lens, which generalizes the :literal:`matrix` of MAD-X and behaves as a multipole: the damap is applied once, whatever the method and the number of slices, between the two half kicks of the thin multipoles :literal:`knl` and :literal:`ksl`, without curvature nor fringe fields (the attribute :literal:`fringe` has no effect). The length and the angle only set the geometry (positions, survey, length of the misalignment), hence a non-zero :literal:`angle` rotates the frame of the survey and the damap must include this change of frame. E.g. a generic map with :literal:`knl` and :literal:`ksl` gives the same particles and damaps, bit for bit, for the methods 2, 4, 6 and 8, for 1 and 3 slices and for :literal:`cmap` true or false, equal to the multipole of half strengths, the generic map without multipoles and the multipole of half strengths, for positrons and electrons, and a misaligned generic map carrying the map of a drift of 1.5 m is the misaligned drift to :const:`3.7e-16` for both directions of the sequence.

**wiggler**, **wire**, **ackicker**
	The straight drift and the kicks with the Yoshida scheme (element defaults :literal:`model='DKD'`, :literal:`method=2`, :literal:`nslice=1`). A :var:`wire` or an :var:`ackicker` of zero length is a single kick and without strength a drift, while a :var:`wiggler` requires a positive length (an error is raised otherwise). The poles of a wiggler alternate along its body, with the ramps of the field given by :literal:`wpole`.

**multipole**, **beambeam**, **nllens**, **linmap**
	A single kick.

**drift**
	One drift per slice, or a single drift for a zero length or for the implicit drifts unless :literal:`implicit=true`.

**patches** (:literal:`translate`, :literal:`xrotation`, :literal:`yrotation`, :literal:`srotation`, :literal:`changeref`, :literal:`changedir`, :literal:`changenrj`)
	A single step without slices.

The :var:`survey` command uses one exact geometric map per slice (straight or curved), a single rotation for thin bending elements (e.g. a :var:`multipole` with an :literal:`angle`), and a single step for the patches, see :doc:`Geometric Maps <mad_phy_geomap>`.

.. _sec.phy.intrg.slc:

Slices
------

The three forms of slicing (number, length weights, callable) are described in the commands :doc:`survey <mad_cmd_survey>` and :doc:`track <mad_cmd_track>`. The slicing of an element is given by its attribute :literal:`nslice` if it is set, otherwise by the attribute :literal:`nslice` of the command, and an element :literal:`nslice` given as a number is raised to the number of slices of the command (the length of its *iterable*, or :const:`1` for a *callable*), i.e. the command sets the minimum number of slices of all the elements.

The sub-elements and the indexes of the slices (:literal:`0..nsl` for the body, :literal:`-1`, :literal:`-3`, :literal:`-4`, :literal:`-2` for the entry, the beginning, the end and the exit) are described with the dynamical tracking in :doc:`track <mad_cmd_track>`.

Slice selectors
---------------
.. _sec.track.slcsel:

The attributes :literal:`save` and :literal:`aper` of the commands accept the name of a slice selector of the module :literal:`MAD.symint.slcsel`, which selects the slice indexes where the action takes place (:literal:`nsl` is the number of slices of the element):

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
:literal:`atbody`       :literal:`1..nsl-1`, inner slices, or one slice if :literal:`nsl=1`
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

The selectors are predicates :literal:`(elm, mflw, lw, islc)` and can be combined with the functions :literal:`ochain` and :literal:`achain` to build user-defined selectors for the attributes :literal:`savesel` and :literal:`apersel` of the commands.

Module
------

The module :literal:`MAD.symint` provides the schemes by order in the tables :literal:`DKD` and :literal:`TKT` (Yoshida, orders 1 to 8) and :literal:`KMK` (Boole, orders 1 to 12), indexed also by the names :literal:`simple`, :literal:`collim`, :literal:`teapot2`, :literal:`teapot3` and :literal:`teapot4`, the single step schemes :literal:`thinonly`, :literal:`driftonly` and :literal:`thickonly`, the selectors :literal:`slcsel`, their bits :literal:`slcbit` and :literal:`getslcbit`, and the helpers :literal:`get_slicing`, :literal:`actionat`, :literal:`action`, :literal:`redo` and :literal:`noredo`. A scheme is called as :literal:`integrate(elm, mflw, elw, thick, kick)`, where the maps :literal:`thick` and :literal:`kick` are called as :literal:`map(elm, mflw, slw, stp)` at each step and the action :literal:`mflw.atslice` after each slice. The functions :literal:`actionat(act, sel)` and :literal:`action(act)` build actions calling :literal:`mflw[act]` at the selected slices, and :literal:`redo` and :literal:`noredo` select the slices that are repeated (radiation with :literal:`'+'`).

Runge-Kutta Integrators
-----------------------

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
