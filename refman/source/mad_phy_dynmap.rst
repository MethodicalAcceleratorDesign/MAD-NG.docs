Dynamic Maps
============
.. _ch.phy.dynmap:

The dynamic maps integrate the particles and the damaps through the elements for the :doc:`track <mad_cmd_track>` command, i.e. also for :doc:`cofind <mad_cmd_cofind>` and :doc:`twiss <mad_cmd_twiss>`. They are written once for both, the particles (orbits) and the damaps (maps of any order, possibly parametric with knobs), from the exact Hamiltonians of the books and the reports of E. Forest and from his code PTC/FPP for most of them. The coordinates, the Hamiltonians of the elements and the signs are in the :doc:`Introduction <mad_phy_intro>`, with :math:`\beta=\beta_0`. The differences of these maps with MAD-X, MADX-PTC and PTC are listed in :doc:`Differences with MAD-X and PTC <mad_phy_differences>`.

The maps of the body of the elements are composed by the schemes of the :doc:`Integrators <mad_phy_integrators>`, which also select the maps according to the model :literal:`'DKD'` or :literal:`'TKT'`. The patches and the fringe fields are applied around the body.

.. _sec.dynmap.body:

Body maps
---------

**drift**
	The exact drift

	.. math::

	   x &\leftarrow x + l\,p_x/p_z, \\
	   y &\leftarrow y + l\,p_y/p_z, \\
	   t &\leftarrow t - l\,(1/\beta+p_t)/p_z + l/\beta, \qquad p_z = \sqrt{(1+\delta)^2 - p_x^2 - p_y^2},

	where the reference time of flight :math:`l/\beta` is not added when :math:`t` is the total path, i.e. with :literal:`totalpath=true` and inside the body of the RF cavities (see their attribute :literal:`no_cavity_totalpath`).

**curved drift**
	The exact drift in a curved reference of curvature :math:`h`, i.e. the rotation of the frame by the angle :math:`hl` around the :math:`y`-axis, for the model :literal:`'DKD'` of the :var:`sbend`.

**kick**
	The kick of the multipoles :literal:`knl` and :literal:`ksl` of the element (including its strengths :literal:`k0`, :literal:`k1`, ... converted to integrated strengths, and the field errors), i.e. the transverse field

	.. math::

	   B_y + iB_x = \sum_n (k_n + i k_{sn}) (x+iy)^n/n!

	integrated over the length of the step.

	In a curved reference, the kick includes the curvature terms of the exact Hamiltonian and the multipoles of the curved field, i.e. the fields of PTC that satisfy the Maxwell equations in the curved frame, expanded by default until the full series is reached, see :ref:`Multipoles in the bends <sec.dynmap.curvmul>`.

	For a thin element with an :literal:`angle` (e.g. a :var:`multipole`), the kick is applied between two exact half rotations of the frame :math:`R_y(\alpha/2)`, as in the survey. This is the symmetric splitting of the exact thin bend :math:`\exp(:\alpha x (1-p_z):)`, with an error :math:`O(\alpha^3)`.

**sbend**
	The exact map of the sector bending magnet with the dipole field :math:`k_0` in the curved reference, without expansion, used by the model :literal:`'TKT'`, the other multipoles being in the kicks. It is regular at zero field and zero curvature: a bend of vanishing angle or field becomes the drift, see :ref:`Weak bends <sec.dynmap.weakbend>`.

**rbend**
	The exact map of the bending magnet with a straight field (parallel faces), used by the model :literal:`'TKT'` for :literal:`straight_field=true`, also regular at zero field.

**quadrupole**
	The model :literal:`'TKT'` splits the exact Hamiltonian into its quadratic part

	.. math::

	   -(1+\delta) + (p_x^2+p_y^2)/(2(1+\delta)) + k_1(x^2-y^2)/2,

	solved exactly with the momentum dependent focusing for the normal and skew (rotated frame) quadrupoles, and the residual part of the exact drift, of order :math:`(p_x^2+p_y^2)^2/(1+\delta)^3`, integrated with the kicks of the other multipoles.

	The linear optics and its chromatic dependence are exact at all orders of the damaps, and the slices only integrate the residual drift and the multipoles. E.g. one slice of method :const:`2` and :const:`256` slices of method :const:`8` differ by :const:`5.7e-12` on :math:`x` and :const:`7.8e-12` on :math:`y` at the exit of a quadrupole of :math:`l=1`, :math:`k_1=0.5`, for a proton of 450 GeV starting at :math:`x=-y=10^{-3}`, :math:`p_x=2p_y=2\cdot 10^{-4}`, :math:`p_t=10^{-2}`.

	The dipole fields :literal:`k0` and :literal:`k0s` of a quadrupole without :literal:`angle`, or with :literal:`angle` and :literal:`straight_field=true`, are part of this exact solution, with their momentum dependence (the field is the one of a pure quadrupole around a shifted centre). Their residual terms raise the method, see :ref:`Quadrupole with a dipole field <sec.dynmap.quadk0>`.

	A quadrupole with :literal:`angle`, gradient and :literal:`straight_field=true` (default) uses the same exact map along the chord of the arc, between the pole faces and the fringe fields of the straight :var:`rbend` (rotations by :literal:`e1+angle/2` and :literal:`e2+angle/2`), the reference time running along the arc. It becomes the quadrupole without angle when the angle vanishes, and an angle only bends the reference.

	A quadrupole with an :literal:`angle` and :literal:`straight_field=false` has a curved field: it is either tracked as an :var:`sbend`, the gradient being in the kicks, or with the fast map, where the quadratic part of the Hamiltonian in the curved frame,

	.. math::

	   \frac{p_x^2+p_y^2}{2(1+\delta)} + \big(q k_0 - h(1+\delta)\big)x + \frac{1}{2}q(k_1+hk_0)x^2 - \frac{1}{2}q k_1y^2,

	is solved exactly at the momentum of each particle, with its time of flight (:math:`h` is the curvature of the reference and :math:`q` the charge). The kicks contain the residual of the exact drift, the curvature term :math:`-hx\,(p_z-(1+\delta))` of the kinetic part by generating functions, and the field of the curved multipoles (as the :var:`sbend`, see :literal:`secnmul`) beyond its quadratic part. The map is symplectic and reversible with any multipole, and both maps converge with the slices to the same solution, see :ref:`Curved quadrupole <sec.dynmap.quadh>` for the choice between them and the measurements. PTC takes its matrix at :math:`\delta=0` (:literal:`GETMAT7R`) and puts the momentum dependence in the kicks. A quadrupole with :literal:`k0`, :literal:`k0s` and without gradient is a straight drift with kicks.

**solenoid**
	The exact map of the solenoid field :literal:`ks` (with the integrated field :literal:`ksi`), the multipoles being in the kicks.

**elseparator**
	The exact map of the electrostatic field :math:`(e_x, e_y)` from :literal:`ex`, :literal:`ey` (or :literal:`exl`, :literal:`eyl` integrated), exact because :math:`p_z` is constant in a uniform electrostatic field, with the thin limit at first order in the voltage for a zero length.

**rfcavity**, **crabcavity**
	The energy kick

	.. math::

	   p_t \leftarrow p_t + \frac{qV}{P_0c}\sin(\phi - \omega t)

	with :math:`\phi = 2\pi\,\text{lag}` (shifted by :math:`-\pi/2` for the :var:`crabcavity`) and :math:`\omega = 2\pi f/c`, and the transverse kicks of the multipoles and of the Bessel expansion of the field (:literal:`n_bessel`) when present.

	The attribute :literal:`rfdf` of the particles shifts the frequency by :math:`f(1+\text{rfdf})` keeping the absolute phase, e.g. for the chromaticity measured by an RF frequency shift. The time is the total path inside the body (unless :literal:`no_cavity_totalpath=true`) and the phase is shifted such that the reference particle sees the phase :math:`2\pi\,\text{lag}` at the center of the cavity. With the relative time (:literal:`totalpath=false`), this holds for every cavity whatever its position, i.e. the cavities are synchronous with the reference particle by construction, while with :literal:`totalpath=true` the phase follows the time from the start of the tracking.

	The transit time factor is integrated by the Gauss-Legendre kicks of the body whatever the number of slices, see :doc:`Integrators <mad_phy_integrators>`, and :literal:`no_cavity_totalpath=true` removes it. E.g. the energy gain of a cavity of 1 m at 200 MHz, for a proton of 10 GeV, :math:`\phi=\pi/2` and one slice of method 2, is :const:`0.408815` times :math:`qV` by default, for :math:`\sin\theta/\theta = 0.408814` with :math:`\theta = \omega l/(2\beta)`. With the option :literal:`nocavglk` of :doc:`MAD <mad_prg_mad>`, the kicks are at the nodes of the method only, and the factor is integrated by the slices: :const:`1`, :const:`0.42831` and :const:`0.40889` for 1, 4 and 64 slices of method 2.

	The energy kick has no transverse part: the transverse focusing of the cavity comes only from its fringe fields (flag :literal:`fringe.rfcav`, not set by default) and from the Bessel terms.

**ackicker**, **wire**, **beambeam**, **nllens**
	The thin kicks of an AC dipole or quadrupole with ramps, of a current carrying wire, of a Gaussian opposite bunch, and of a nonlinear lens, see :doc:`Elements <mad_gen_elements>`. They change only :math:`p_x` and :math:`p_y` by the gradient of a potential that depends only on :math:`x` and :math:`y` (and on the turn for the AC kickers), hence they are symplectic and do not depend on :math:`p_t`.

	- The :var:`wire` kick is the Biot-Savart field of a straight wire segment of length :literal:`l_phy` integrated over the length :literal:`l_int`, attractive for a current parallel to the motion of particles of positive charge. For :math:`l_{\text{phy}}\gg l_{\text{int}}, r`, it is :math:`\mu_0 I l_{\text{int}}/(2\pi r B\rho)`: the relative difference is :math:`10^{-2}`, :math:`2.0\cdot 10^{-6}` and :math:`2.0\cdot 10^{-10}` for :literal:`l_phy` of 1, 10 and :math:`10^3` m, with :math:`l_{\text{int}}=1` m and :math:`r=1` cm.
	- The :var:`beambeam` kick is the field of a Gaussian bunch (round below :literal:`sigtol`), with the velocity factor of the force at the reference velocity. The round head-on kick is :math:`2N r_p (1-e^{-r^2/2\sigma^2})/(\gamma r)\cdot(1+\beta^2)/(2\beta^2)`, reproduced to :const:`6e-12` (relative, the rounding of the constants) for protons of 7 TeV. The kicks of :literal:`bbdir=-1` and :literal:`bbdir=1` agree with :math:`2N r_p q_bF\,(1-e^{-r^2/2\sigma^2})/(\gamma\beta r)`, :math:`F` being the velocity factor of :doc:`Elements <mad_gen_elements>` and :math:`r_p` computed from the constants of MAD-NG, to :math:`4\cdot10^{-16}` (relative), for protons of 7 GeV at :math:`r=5` mm, :math:`\sigma=1` mm, :math:`N=10^{11}`, :math:`q_b=\pm 1` and bunches of 7 and, for :literal:`bbdir=1`, 5 GeV. The 6D kick (:literal:`bb6D`) is not yet implemented.
	- The :var:`nllens` kick is the gradient of the Danilov-Nagaitsev potential, analytic inside the cut :math:`|x|<c_\text{nll}` at :math:`y=0`. Its linear part is a thin quadrupole of integrated strength :math:`2k_\text{nll}/c_\text{nll}^2`, focusing horizontally for a positive charge.

	Without :literal:`kckorbit`, the :var:`wire` and the :var:`beambeam` leave the particles unchanged and remove the constant part of the kick of the damaps, i.e. only the optics changes.

**linmap**, **genmap**
	The linear map built from two sets of optical functions, and the generic map given by a damap, a thin lens applied once between the two half kicks of its multipoles (:literal:`genm_thin`), see :doc:`Elements <mad_gen_elements>`.

Patches
-------

The patches :literal:`xrotation`, :literal:`yrotation`, :literal:`srotation`, :literal:`translate` and :literal:`changeref` are the exact maps of the changes of frame of the :doc:`Geometric Maps <mad_phy_geomap>`, i.e. the rotations of the frame (drift to the rotated plane) and the translations (exact drift to the shifted plane), with the same dependence on the directions. The :literal:`changedir` patch reverses the direction of the elements, and the :literal:`changenrj` patch changes the reference energy of the beam by :literal:`dnrj` and rescales the momenta of the particles attached to the reference beam. The tilt and the misalignments of the elements use the same maps around the body.

.. _sec.dynmap.fringe:

Fringe fields
-------------

The fringe fields are applied at the ends of the body, in the tilted frame of the element, according to the bits of the attribute :literal:`fringe` of the element restricted by the bits of the attribute :literal:`fringe` of the command (:const:`true` keeps all the bits, :const:`false` none), see :ref:`Flags <sec.elm.flgs>` of the chapter :doc:`Elements <mad_gen_elements>`. The attributes :literal:`kill_ent_fringe` and :literal:`kill_exi_fringe` of the elements remove them at the entry or at the exit. By default, only the :var:`sbend`, the :var:`rbend` and the :var:`wiggler` (:literal:`fringe.bend`, at every pole face for the wiggler) and the :var:`solenoid` (:literal:`fringe.solen`) have fringe fields, e.g. a quadrupole needs :literal:`fringe=fringe.mult`. The flags and the kill attributes remove only the fringe fields: the pole face rotation, the pole face curvature and the wedge are the geometry of the element and are always applied. Hence with :literal:`fringe=false`, a bending magnet keeps its horizontal edge focusing :math:`k_0\tan e_1` and loses its vertical edge focusing :math:`-k_0\tan(e_1-\psi)`, with :math:`\psi = 2k_0\,\text{hgap}\cdot\text{fint}\,(1+\sin^2 e_1)/\cos e_1`, both reproduced by the linear map to :math:`10^{-16}`. In the order of the forward entry (reversed at the exit):

**pole face rotation**
	The rotation of the frame by the pole face angle :literal:`e1` (resp. :literal:`e2`) of the bending elements, and the exact map of the pole face curvature :literal:`h1` (resp. :literal:`h2`).

**bend** (flag :literal:`fringe.bend`)
	The fringe field of the dipole field of finite extent :math:`2\,\text{hgap}\cdot\text{fint}` (resp. :literal:`fintx`, :literal:`fint` if :const:`false`), through second order in the field strength. The hard-edge part is exact in the angles, and the finite extent adds the term in :math:`y^4` of SAD with the coefficient :math:`k_0^2/(36\cdot 2\,\text{hgap}\cdot\text{fint}\,(1+\delta))`, which grows when the field integral decreases and is set to zero for :math:`|2\,\text{hgap}\cdot\text{fint}| \leq 10^{-10}` m (:literal:`minlen`, where it is undefined, also for a parameter), as in PTC for :math:`\text{fint}=0`. At a hard edge, i.e. :math:`|2\,\text{hgap}\cdot\text{fint}| \leq 10^{-10}` m (:literal:`minlen`) and not a parameter, the same map is evaluated without the trigonometric functions, through the exact identities :math:`\tan(\arctan u) = u` and :math:`1/\cos^2(\arctan u) = 1+u^2` (the maps of Lua and C++ are equal bitwise, damaps of order 3). At normal incidence its vertical focusing is :math:`k_0^2\,2\,\text{hgap}\cdot\text{fint}/(1+\delta)`, i.e. it varies as the inverse of the momentum, as given by the integration of the Lorentz force through a soft fringe. PTC (FPP) takes this term proportional to :math:`p_z` instead, i.e. both agree on momentum and differ by a relative :math:`2\delta` off momentum.

**mult** (flag :literal:`fringe.mult`)
	The hard-edge fringe fields of the multipoles up to the order :literal:`frngmax`, i.e. the map of PTC (:literal:`MULTIPOLE_FRINGE`) at first order in the strengths with the slopes :math:`p_{x,y}/(1+\delta)`, without the normal dipole when :literal:`fringe.bend` is set. The map is symplectic, e.g. :const:`1.1e-15` for the linear map of a quadrupole of 1 m with :math:`k_1=0.5` and :math:`k_2=5` at :math:`x=2\cdot 10^{-2}`, and its inverse for the backward tracking is solved by three Newton iterations. The attribute :literal:`frngmax` of the command is :const:`2` by default (dipole and quadrupole), and a value set on the element takes precedence, hence the fringe of a sextupole needs :literal:`frngmax=3` on the command or on the element, e.g. :const:`-4.6e-9` on :math:`p_x` for :math:`l=0.5`, :math:`k_2=20` at :math:`x=10^{-2}`, :math:`y=5\cdot 10^{-3}` for a proton of :const:`10` GeV.

**qsad** (flag :literal:`fringe.qsad`)
	The quadrupole fringe field of SAD with the parameters :literal:`f1` and :literal:`f2` (Lee-Whiting formula); the flag includes the bit of :literal:`fringe.mult`.

**wedge**
	The rotation of the frame back to the reference of the body, with the exact dipole map of the wedge. For the bending elements with a quadrupole field and a pole face angle :math:`e`, it also applies the kick of the gradient in the corner between the straight pole face and the plane of the body. The kick is the hard-edge limit, exact in :math:`e`, of the field derived from the potential :math:`k_1[xy\,f(z-x\tan e) + \tan e\,y^3 f'/3]`, which satisfies the Maxwell equations up to terms that vanish with the extent of the edge. In the frame of the body it is :math:`p_x \leftarrow p_x + k_1\tan e\,(x^2-y^2)` and :math:`p_y \leftarrow p_y - 2k_1\tan e\,xy`, at the entry and at the exit, with or without fringe fields. It is applied in the frame of the face as :math:`k_1\sin e\,(\cos^2 e\,x^2 - y^2)` and :math:`-2k_1\sin e\,xy`. With :literal:`fringe.mult`, the multipole fringe already contains a quarter of the terms in :math:`\sin e`, hence the coefficients :math:`\cos^2 e+1/4` and :math:`3/4`. MAD8 and PTC use the small angle limit :math:`e` instead of :math:`\tan e`, i.e. they differ by :math:`O(e^3)`. E.g. for :math:`k_1=0.3` and :math:`e=0.5` at :math:`x=10^{-2}`, :math:`y=-5\cdot 10^{-3}`, the kick of the code equals :math:`k_1\tan e\,(x^2-y^2)` in the frame of the body to :math:`10^{-18}`. As in PTC, this kick is applied only to the bends with a curved body: it is missing for a bend without :literal:`angle` and for an :var:`rbend` with :literal:`straight_field=true` (e.g. with a field :math:`k_0=0.02` and :math:`l=1` for :math:`e_1=0.5`, :math:`k_1=0.3`, :math:`x=10^{-2}` and :math:`y=-5\cdot 10^{-3}`, :math:`1.04\cdot 10^{-5}` on :math:`p_x` at the exit between the angles :math:`0` and :math:`10^{-9}`). The example :literal:`ex-rk-edge` validates this law and the entry of an :var:`sbend` against a soft edge integrated from the Maxwell equations, see :doc:`Integrators <mad_phy_integrators>`.

**solen** (flag :literal:`fringe.solen`)
	The fringe fields of the solenoid, hard-edge (identity in canonical coordinates) or soft-edge with :literal:`sol_fringe` (T. Gorlov), see the :var:`solenoid` element.

**rfcav** (flag :literal:`fringe.rfcav`)
	The transverse kicks, linear in :math:`x` and :math:`y`, and the energy change, quadratic in :math:`x` and :math:`y`, of the longitudinal field at the ends of the RF cavity, i.e. the transverse focusing of the cavity, e.g. :const:`3.5e-6` on :math:`p_x` at :math:`x=10^{-2}` for a cavity of :const:`5` MV, :const:`200` MHz and :const:`1` m, :literal:`lag=0.1` and a proton of :const:`10` GeV.

The true parallel :var:`rbend` adds the displacement of its body relative to the chord at the ends.

.. _sec.dynmap.elements:

Elements
--------

The scheme and the maps of an element depend on its kind, its attributes and the model. An element of zero length that defines a strength per unit length (e.g. :literal:`k1` of a quadrupole, :literal:`ks` of a solenoid) emits a warning:

**sbend**, **rbend**
	The model :literal:`'TKT'` uses the exact map of the bending magnet (curved for :var:`sbend`, straight for :var:`rbend` with :literal:`straight_field=true`) with the Yoshida scheme and the multipoles as kicks, or one thick map per slice if the element has only its dipole field or no field. The model :literal:`'DKD'` uses the exact curved (resp. straight) drift and puts the dipole field and the multipoles in the kicks. A weak or zero field and a small curvature do not change the model, because the exact body is regular (map of D. Sagan below :math:`10^{-3}` of bending angle per step, :math:`10^{-5}` for the straight body, and the exact drift without field, see :var:`sbend` in :ref:`Body maps <sec.dynmap.body>`): without multipoles the method does not matter, and with multipoles the rules of the other bends apply. With a multipole of order :math:`\geq 2` (gradient or higher, errors included), the multipoles are integrated by the kicks of the Yoshida scheme and the numerical order of the command is raised to :const:`4` at least (linear optics exact in the body), then according to the phase of their local gradient, see the attribute :literal:`method` of :doc:`track <mad_cmd_track>`. A bending magnet requires a positive length (an error is raised otherwise). An :var:`sbend` with a zero :literal:`angle` is a straight magnet, and an :var:`rbend` without :literal:`straight_field` is tracked as an :var:`sbend` with the pole faces :literal:`e1+angle/2` and :literal:`e2+angle/2`.

**quadrupole**
	The model :literal:`'TKT'` uses the thick map of the quadrupole with the Yoshida scheme: normal (:literal:`k1`), skew (:literal:`k1` and :literal:`k1s` in the frame rotated by :math:`-\frac{1}{2}\tan^{-1}(k1s/k1)`) or combined function (with :literal:`angle`). The dipole fields :literal:`k0` and :literal:`k0s` are in the normal and skew thick maps. The model :literal:`'DKD'`, or a quadrupole without :literal:`k1`, :literal:`k1s` and :literal:`angle`, uses the straight drift and the kicks. In the thick maps of a straight field, the dipole fields raise a numerical method of the command to :const:`4`, :const:`6` or :const:`8`, or keep the method :const:`2` with its kicks at the nodes of Simpson, see :ref:`Quadrupole with a dipole field <sec.dynmap.quadk0>`. Without gradient, the rule of the dipole kicks applies (:const:`6` above 1 mrad per slice). With :literal:`'DKD'` and a gradient, a quadrupole without sextupole or higher component keeps the method of the command. A quadrupole with :literal:`angle` and a gradient (:literal:`k1` or :literal:`k1s`), for :literal:`straight_field=true` (default) in the model :literal:`'TKT'`, uses the exact thick map with its dipole terms along the chord between the pole faces of the straight :var:`rbend`, see :ref:`Body maps <sec.dynmap.body>` (an error is raised for :math:`|e+\text{angle}/2|\geq\pi/2` at a face). Without gradient, in the model :literal:`'DKD'`, or with :literal:`e1` or :literal:`e2` set to :const:`false` (parallel faces), it is tracked as a straight :var:`rbend`. For :literal:`straight_field=false`, it is tracked as an :var:`sbend` or with the fast map of :ref:`Body maps <sec.dynmap.body>`, according to its attribute :literal:`fastmap`: :const:`nil` (default) chooses the fast map when it is faster and at least as accurate, :const:`true` asks for it, :const:`false` never uses it. The model :literal:`'DKD'` and the damaps whose variables have an order above 2 (the order of the parameters does not count) always use the :var:`sbend`, see :ref:`Curved quadrupole <sec.dynmap.quadh>`. With a sextupole or higher component, a numerical order of the command is raised to :const:`4` at least, then according to the phase of the local gradient of the kicks plus the focusing :math:`k_1` of the thick map, which does not commute with the kicks, the own gradient being exact in the thick map.

**sextupole**, **octupole**, **decapole**, **dodecapole**
	The straight drift and the kicks with the Yoshida scheme, where a numerical order given by the command is raised to :const:`4` at least and on the local gradient of the kicks (see the attribute :literal:`method` of :doc:`track <mad_cmd_track>`), or a single kick for a zero length. With a non-zero :literal:`angle`, they are tracked as bending magnets.

**kicker**, **hkicker**, **vkicker**, **tkicker**
	The straight drift and the kicks with the Yoshida scheme, where a numerical order given by the command is raised to :const:`6` for a dipole kick above 1 mrad per slice and to :const:`4` with a gradient or higher multipoles, then on the phase of their local gradient (see the attribute :literal:`method` of :doc:`track <mad_cmd_track>`).

**solenoid**
	The exact map of the solenoid (or the straight drift if :literal:`ks` is zero) with the Yoshida scheme and the multipoles as kicks, at the order :const:`4` at least with a gradient or higher, then according to the phase of the local gradient of the kicks plus the focusing :math:`(k_s/2)^2` of the exact map. A solenoid of zero length with :literal:`lrad>0` is a thin solenoid in the model :literal:`'DKD'`, an error otherwise.

**rfcavity**, **crabcavity**
	The straight drift and the kicks of the RF field and of the multipoles with the scheme of the :ref:`Gauss-Legendre kicks <ch.phy.intrg>` (the Yoshida scheme whose kicks follow the RF phase in the slice), at the order of the method, which is kept for the RF field and raised for the multipoles as for the static ones (see :literal:`method` of :doc:`track <mad_cmd_track>`), or a single kick for a zero length. The phase running in a slice is integrated whatever its length, e.g. one slice gives the transit time factor.

**elseparator**
	The exact thick map of the electrostatic separator with the Yoshida scheme and the multipoles as kicks (at the order :const:`4` at least with a gradient or higher, then on the phase of the local gradient), as the other thick elements, i.e. of the order of the method in the slices, one thick map per slice without multipoles, or a single kick for a zero length. E.g. for a separator of 0.5 m with :math:`e_x = 50` MV/m and a sextupole field :literal:`knl={0,0,10}` (:math:`k_2=20`), a proton of 10 GeV at the large amplitudes :math:`x=10^{-2}`, :math:`y=-5\cdot 10^{-3}`, :math:`p_t=10^{-2}`, and one slice, the largest difference on the coordinates against the integration of the Lorentz force (see the verification below) is :const:`1.5e-7` by default (method raised to 4, also when the method 2 is asked on the command), :const:`7.6e-10` with the method 6 and :const:`1.6e-11` with the method 8, for coordinates of order :math:`10^{-2}`.

**genmap**
	A thin lens, which generalizes the :literal:`matrix` of MAD-X and behaves as a multipole: the damap is applied once, whatever the method and the number of slices, between the two half kicks of the thin multipoles :literal:`knl` and :literal:`ksl`, without curvature nor fringe fields (the attribute :literal:`fringe` has no effect). The length and the angle only set the geometry (positions, survey, length of the misalignment), hence a non-zero :literal:`angle` rotates the frame of the survey and the damap must include this change of frame. E.g. a generic map with :literal:`knl` and :literal:`ksl` gives the same particles and damaps, bit for bit, for the methods 2, 4, 6 and 8, for 1 and 3 slices and for :literal:`cmap` true or false, equal to the multipole of half strengths, the generic map without multipoles and the multipole of half strengths, for positrons and electrons, and a misaligned generic map carrying the damap of a drift of 1.5 m is the misaligned drift to the truncation of the damap, for both directions of the sequence (misalignments of 1 to 3 mm, 1 to 2 mrad and 10 mrad in tilt, particle at zero, proton of 10 GeV): :const:`3.8e-6`, :const:`7.5e-9`, :const:`1.4e-11`, :const:`2.8e-14` and the rounding for the orders :const:`1` to :const:`5`.

**wiggler**, **wire**, **ackicker**
	The straight drift and the kicks with the Yoshida scheme (element defaults :literal:`model='DKD'`, :literal:`nslice=1`), at the order of the method, raised to :const:`6` for a dipole kick above 1 mrad per slice (a pole of a :var:`wiggler`, an AC dipole), and to :const:`4` at least then on the phase for a gradient (the field :math:`1/r` of a :var:`wire` at the orbit, an AC quadrupole). A :var:`wire` or an :var:`ackicker` of zero length is a single kick and without strength a drift, while a :var:`wiggler` requires a positive length (an error is raised otherwise). The poles of a wiggler alternate along its body, with the ramps of the field given by :literal:`wpole`.

**multipole**, **beambeam**, **nllens**, **linmap**
	A single kick.

**drift**
	One drift per slice, or a single drift for a zero length or for the implicit drifts unless :literal:`implicit=true`.

**patches** (:literal:`translate`, :literal:`xrotation`, :literal:`yrotation`, :literal:`srotation`, :literal:`changeref`, :literal:`changedir`, :literal:`changenrj`)
	A single step without slices.

Examples
--------

The following example compares the tracking of a quadrupole with and without its multipole fringe fields:

.. code-block:: mad

    local sequence, beam, track in MAD
    local quadrupole in MAD.element
    local fringe in MAD.dynmap
    local printf in MAD.utility
    local seq = sequence 'line' { l=2, refer='entry',
      quadrupole 'q' { at=0.5, l=1, k1=0.5, fringe=fringe.mult } }
    seq.beam = beam { particle='proton', energy=1 }
    local X0 = {x=1e-2, y=1e-2}
    local t1 = track { sequence=seq, X0=X0 }
    local t0 = track { sequence=seq, X0=X0, fringe=false }
    printf("%.6e %.6e\n", t1.px[#t1], t0.px[#t0]) -- -4.593954e-03 -4.593623e-03
    printf("%d %d %d\n", fringe.bend, fringe.mult, fringe.comb) -- 1 2 3

.. _sec.dynmap.weakbend:

Weak bends
----------

Two exact maps are used. The map of E. Forest (PTC, :literal:`SSEC`) applies when the bending angles of the step, the dipole kick :math:`|k_0 l\,w\,q|` and the angle of the reference :math:`|h\,l\,w|` (:math:`w` the length weight of the step), are both at least :math:`10^{-3}`. Otherwise the map of D. Sagan (Bmad) applies, which is regular at zero field and zero curvature.

A bend without field, i.e. :math:`|k_0 l| \leq 10^{-15}` (:literal:`minang`, :math:`k_0 l` being an angle) and not a parameter (a knob on :literal:`k0` is always integrated, even of zero nominal value), is the exact curved drift: the kick below :literal:`minang` is neglected, i.e. an error of at most :math:`10^{-15}` on :math:`p_x`, while :math:`k_0 l = 5\cdot 10^{-11}` is integrated.

The map of Forest divides by the dipole kick and loses digits in the damaps, as about :math:`2\cdot 10^{-17}/|k_0 l|`. The following table gives the largest coefficient of its difference to the map of Sagan (maps called directly, damaps of order 2, matched field, :math:`l=1`), while the particles keep :math:`6\cdot 10^{-15}`:

========================  ===================
:math:`h`                 Forest - Sagan
========================  ===================
:math:`10^{-2}`           :const:`1.9e-15`
:math:`10^{-3}` (switch)  :const:`3.3e-14`
:math:`10^{-5}`           :const:`1.9e-12`
:math:`10^{-7}`           :const:`3.7e-10`
:math:`10^{-12}`          :const:`1e-5`
========================  ===================

The map of Sagan stays at the rounding. E.g. 4 slices equal 1 slice to :math:`2\cdot 10^{-15}` for the damaps of order 2 of an angle :math:`10^{-9}` with a matched field, of an angle :math:`10^{-6}` with :math:`k_0 = 2\cdot 10^{-6}`, and of an angle :math:`10^{-2}` with :math:`k_0 = 10^{-8}`, a weak kick in a large curvature for which the map of Forest gives :math:`1.9\cdot 10^{-9}`. Both maps agree to :math:`4.0\cdot 10^{-15}` at an angle of :math:`5.1\cdot 10^{-3}` (LHC dipole) and to :math:`3.3\cdot 10^{-14}` at :math:`10^{-3}`, i.e. the loss of the map of Forest at the switch (damaps of order 2, protons of 450 GeV, :math:`l=1`, :math:`x=-y=10^{-3}`, :math:`p_x=-p_y=10^{-5}`, :math:`p_t=10^{-4}`). The map of Sagan is used only below the switch because it is slower with the damaps of high order, hence the standard dipoles without slices keep the map of Forest.

For the body of an :var:`rbend` with a straight field, the map of E. Forest (PTC, :literal:`SPAR`) applies when the dipole kick of the step :math:`|k_0 l\,w\,q|` is at least :math:`10^{-5}`, the map of D. Sagan below, and the exact straight drift without field (:math:`|k_0 l| \leq 10^{-15}` and not a parameter, as for the :var:`sbend`). The map :literal:`SPAR` is better conditioned than :literal:`SSEC`: it agrees with the map of Sagan to :math:`9\cdot 10^{-16}` at a kick of :math:`10^{-5}` (damaps of order 2, :math:`7\cdot 10^{-15}` at order 6, same conditions as the :var:`sbend`), hence its lower switch (e.g. :math:`1.3\cdot 10^{-15}` against the model :literal:`'DKD'` of order 8 with 64 slices for the damaps of order 2 of an angle :math:`10^{-2}` with :math:`k_0 = 10^{-8}`).

.. _sec.dynmap.curvmul:

Multipoles in the bends
-----------------------

In a curved reference, each multipole gets terms in :math:`(hx)^m` and :math:`(hy)^m`, expanded up to the degree :literal:`secnmul` minus one (element or command attribute). An explicit value below the number of multipoles also drops the highest multipoles, e.g. a sextupole field needs at least :const:`3`, and each additional degree gains about a factor :math:`hr` at the radius :math:`r`. The following table gives the error on :math:`p_x` (:math:`-2.156\cdot 10^{-3}`) against the full series (:literal:`secnmul=20`) for an :var:`sbend` of length 2, angle 0.1, :math:`k_1=0.05`, :math:`k_2=0.5` at :math:`x=2\cdot10^{-2}`, :math:`y=10^{-2}`:

======================  ====================
:literal:`secnmul`      Error on :math:`p_x`
======================  ====================
:const:`2`              :const:`1.3e-4`
:const:`3`              :const:`5e-8`
:const:`4`              :const:`5e-11`
:const:`5`              :const:`4e-14`
:const:`6`              rounding
:const:`-1` (default)   :const:`0`
:const:`-2`             :const:`5e-11`
======================  ====================

The default strategy :const:`-1` reaches the full series, while :const:`-2` uses the order of the damaps plus the number of multipoles plus one, i.e. :const:`4` for the particles.

The thin kick between two half rotations of the frame, used by the thin elements with an :literal:`angle`, has an error of :math:`1.1\cdot 10^{-4}` for :math:`\alpha = 0.02` and :math:`1.4\cdot 10^{-5}` for :math:`\alpha=0.01` against the exact thin bend (largest sum over a variable of the absolute values of the coefficients of the map of order 4, proton of 1.2 GeV), see the example of :literal:`exppb` in :doc:`DAmap <mad_mod_diffmap>`.

.. _sec.dynmap.quadk0:

Quadrupole with a dipole field
------------------------------

This section gives the error of the integration of a quadrupole with :literal:`k0`, :literal:`k0s` or :literal:`angle`, and the rule that chooses its method from it.

The quadratic part of the Hamiltonian is solved exactly with the dipole fields, see :ref:`Body maps <sec.dynmap.body>`. The residual of the exact drift then acts along the orbit bent by the dipole. A dipole kick :math:`\theta = k_0l` leaves with one slice of method 2 set on the element (one kick in the middle of the slice), for :math:`k_1\to 0`, the errors :math:`-\theta^2l/8` on :math:`R_{12}` and :math:`-\theta^2l/24` on :math:`R_{34}` (measured against 32 slices of method 8, :math:`l=1`, :math:`k_1=10^{-6}`, :math:`\theta=2\cdot10^{-3}`: :math:`-5.000\cdot10^{-7}` and :math:`-1.667\cdot10^{-7}`), and with one slice of method 4 the error :math:`-0.0186\,\theta^4l` on :math:`R_{12}` (measured at :math:`\theta=20` mrad).

When the rule below keeps the method 2 of the command, the kicks are at the nodes of Simpson, i.e. at the two ends and the middle of each slice with the weights :math:`\frac{1}{6}, \frac{4}{6}, \frac{1}{6}`. The quadrature of the residual is then of order 4 and the error of the matrix is the one of the method 4 or below, for three kicks and two thick maps per slice (the kicks of the ends are shared by the neighbour slices). For :math:`k_1\to 0` with one slice, the error left on :math:`R_{12}` is :math:`\theta^4l/64` (quadrature of :math:`\frac{15}{8}p^4`; measured as above, :math:`1.547\cdot10^{-10}` at :math:`\theta=10` mrad for :math:`1.563\cdot10^{-10}`). A method 2 set on the element keeps the kick in the middle.

With the gradient, the error of the matrix is, at the first order in the residual of the exact drift, :math:`\theta^2` times a coefficient that depends on :math:`u=|k_1|l^2` of the element, the plane of the dipole, the number of slices and the method. The rule uses this coefficient, in closed form and exact at this order for a kick :math:`\theta` in a principal plane of the gradient and equal slices: the error is the quadrature error of the kicks of the method on a product of trigonometric and hyperbolic functions of :math:`\sqrt{u}`. For the method 2, it is the one of the kick in the middle of the slices, which is larger than the error with the nodes of Simpson, the latter being at most :math:`7.2\cdot10^{-6}` for the kicks of the focusing plane that keep the method 2 at :math:`k_1=4`, :math:`2.1\cdot10^{-6}` at :math:`k_1=0.5` and :math:`1.7\cdot10^{-6}` at :math:`k_1=-0.5` (:math:`l=1`, one slice, 0.1 mrad steps, against 32 slices of method 8). It is the error of the matrix for the element and all its slices, over the entries :math:`R_{11}, R_{12}/l, R_{21}l, R_{22}` of the two planes.

The largest coefficient for :math:`\theta\to 0` (:math:`\theta=5` mrad, :math:`l=1`, protons of 6.5 TeV on axis) measured against a Runge-Kutta integration of the equations of motion and of their variational equations, independent of MAD-NG, is, for the methods set on the element and for the method 2 kept by the rule (default, nodes of Simpson):

.. list-table::
   :header-rows: 1
   :widths: 24 12 14 25 25

   * - Plane of the dipole
     - :math:`u`
     - Method
     - 1 slice
     - 2 slices
   * - focusing
     - 0.5
     - 2
     - 0.0732
     - 0.0157
   * -
     -
     - 2 (Simpson)
     - 5.3e-3
     - 2.7e-4
   * -
     -
     - 4
     - 6.6e-3
     - 3.2e-4
   * -
     -
     - 6
     - 4.3e-5
     - 5.4e-7
   * -
     - 1
     - 2
     - 0.113
     - 0.0197
   * -
     -
     - 2 (Simpson)
     - 1.25e-2
     - 5.0e-4
   * -
     -
     - 4
     - 1.60e-2
     - 6.1e-4
   * -
     -
     - 6
     - 1.9e-4
     - 1.7e-6
   * -
     - 4
     - 2
     - 0.333
     - 0.0321
   * -
     -
     - 2 (Simpson)
     - 8.2e-2
     - 2.8e-3
   * -
     -
     - 4
     - 0.125
     - 3.6e-3
   * -
     -
     - 6
     - 4.3e-3
     - 4.2e-5
   * - defocusing
     - 0.5
     - 2
     - 0.212
     - 0.0608
   * -
     -
     - 2 (Simpson)
     - 1.22e-2
     - 8.9e-4
   * -
     -
     - 4
     - 1.40e-2
     - 1.05e-3
   * -
     -
     - 6
     - 8.5e-5
     - 1.6e-6
   * -
     - 1
     - 2
     - 0.326
     - 0.103
   * -
     -
     - 2 (Simpson)
     - 3.4e-2
     - 2.8e-3
   * -
     -
     - 4
     - 3.8e-2
     - 3.3e-3
   * -
     -
     - 6
     - 4.5e-4
     - 9.7e-6
   * -
     - 4
     - 2
     - 4.06
     - 1.73
   * -
     -
     - 4
     - 1.22
     - 0.256
   * -
     -
     - 6
     - 9.2e-2
     - 3.8e-3

The limit :math:`u\to 0` of method 2 set on the element is :math:`1/(8n^2)` for :math:`n` slices. For a kick tilted from the principal planes, or unequal slices, the rule uses an upper bound (leading term, kick in the defocusing plane, longest slice), hence a method higher than needed in some cases. The next order in the angle is estimated. A numerical method of the command is raised to the first of :const:`2`, :const:`4`, :const:`6` and :const:`8` with an estimate below :math:`3\cdot 10^{-5}`. If none is, the one of smallest estimated error is taken (not always :const:`8`, whose far kicks are worse in strong gradients), with the warning "dipole kick integrated too coarsely", which recommends the smallest number of equal slices that brings the estimate of this element below :math:`3\cdot 10^{-5}`, to set on the element or on the command, see :literal:`method` in :doc:`Track <mad_cmd_track>`.

For :math:`l=1` and a kick in a principal plane, the method of the rule is, the method 2 with the nodes of Simpson (largest kick in mrad; :math:`u\to 0`: :math:`k_1=10^{-6}`):

.. list-table::
   :header-rows: 1
   :widths: 24 12 14 25 25

   * - Plane of the dipole
     - :math:`u`
     - Slices
     - Method 2 up to
     - Method 4 up to
   * - any
     - 0
     - 1
     - 15.5
     - 200.4
   * -
     -
     - 2
     - 31.0
     - 400.8
   * - focusing
     - 0.5
     - 1
     - 20.2
     - 66.4
   * -
     -
     - 2
     - 43.6
     - 252.5
   * -
     - 1
     - 1
     - 16.3
     - 43.2
   * -
     - 4
     - 1
     - 9.5
     - 15.5
   * - defocusing
     - 0.5
     - 1
     - 11.9
     - 46.0
   * -
     -
     - 2
     - 22.2
     - > 120
   * -
     - 1
     - 1
     - 9.6
     - 28.1
   * -
     - 4
     - 1
     - 2.7
     - 5.0

The following table gives the largest error of the matrix (all elements, lengths in m) of the default against the same integration, over 11 kicks of 2 to 60 mrad of the element (:math:`l=1`, protons of 6.5 TeV on axis). It stays below :math:`3\cdot 10^{-5}`, except without any method below it (the method 2 is the one with the nodes of Simpson):

.. list-table::
   :header-rows: 1
   :widths: 20 20 34 26

   * - :math:`k_1`
     - Slices
     - Plane of the dipole
     - max :math:`|\Delta R|`
   * - 0.5
     - 1
     - horizontal (focusing)
     - 2.4e-5
   * -
     - 2
     -
     - 1.2e-6
   * - -0.5
     - 1
     - horizontal (defocusing)
     - 2.3e-5
   * -
     - 2
     -
     - 3.8e-6
   * - 1
     - 1
     - horizontal (focusing)
     - 2.6e-5
   * -
     - 2
     -
     - 2.2e-6
   * - -1
     - 1
     - horizontal (defocusing)
     - 2.4e-5
   * -
     - 2
     -
     - 1.2e-5
   * - 2
     - 1
     - horizontal (focusing)
     - 2.8e-5
   * -
     - 2
     -
     - 1.9e-6
   * - -2
     - 1
     - horizontal (defocusing)
     - 2.4e-5
   * -
     - 2
     -
     - 1.8e-5
   * - 4
     - 1
     - horizontal (focusing)
     - 2.8e-5
   * -
     - 2
     -
     - 1.3e-5
   * - -4
     - 1
     - horizontal (defocusing)
     - 3.8e-4 (with the warning)
   * -
     - 2
     -
     - 2.6e-5

With 400 random tilted kicks of 2 to 52 mrad (:math:`|k_1|\leq 2`, :math:`|k_{1s}|\leq 1`, 1, 2, 4 or unequal slices), the error of the default against the same integration is at most :math:`1.6\cdot 10^{-5}`, and the method of the rule is higher than needed (than the smallest method set on the element with an error below :math:`3\cdot 10^{-5}`) in 117 cases.

In the strong gradient, e.g. for :math:`k_1=-4`, :math:`k_0=0.05` (:math:`l=1`, the same particle), the error of the matrix against the same integration is:

.. list-table::
   :header-rows: 1
   :widths: 20 50 30

   * - Slices
     - Integration
     - max :math:`|\Delta R|`
   * - 1
     - default (raised to method 6, with the warning)
     - 2.5e-4
   * -
     - method 4 set on the element
     - 3.1e-3
   * -
     - method 8 set on the element
     - 1.8e-2
   * - 2
     - default (raised to method 6)
     - 1.1e-5

The following table gives the largest absolute difference between the transverse coordinates :math:`(x,p_x,y,p_y)` computed by MAD-NG and by the integration of the Lorentz force (see :ref:`Verification <sec.dynmap.verif>`) at the exit of a quadrupole of 1 m, and the same relative to the largest of these coordinates at the exit (about :math:`k_0l`, or :math:`10^{-3}` without and with :math:`k_0l=0.5` mrad). The particle is a proton of 10 GeV starting at :math:`x=-y=10^{-3}`, :math:`p_x=2p_y=2\cdot 10^{-4}`, :math:`p_t=10^{-2}`, without fringe fields, and one slice is used unless stated:

.. list-table::
   :header-rows: 1
   :widths: 34 34 16 16

   * - Quadrupole
     - Integration
     - \|MAD-NG - reference\|
     - Relative
   * - :math:`k_1=0.5`
     - default (method 2)
     - 7.8e-12
     - 6.7e-9
   * - :math:`k_1=0.5`, :math:`k_0=5\cdot10^{-4}`
     - default (method 2, nodes of Simpson)
     - 2.3e-12
     - 2.0e-9
   * -
     - 4 slices
     - 7.2e-15
     - 6.3e-12
   * - :math:`k_1=0.5`, :math:`k_0=10^{-2}`
     - default (method 2, nodes of Simpson)
     - 2.7e-9
     - 2.9e-7
   * -
     - 4 slices
     - 8.5e-12
     - 9.0e-10
   * -
     - method 2 set on the element
     - 5.4e-8
     - 5.7e-6
   * -
     - method 6 set on the element
     - 1.9e-11
     - 2.0e-9
   * - :math:`k_1=0.5`, :math:`k_0=2\cdot10^{-2}`
     - default (method 2, nodes of Simpson)
     - 2.1e-8
     - 1.1e-6
   * -
     - method 4 set on the element
     - 2.6e-8
     - 1.4e-6
   * - :math:`k_1=0.5`, :math:`k_0=6\cdot10^{-2}`
     - default (raised to method 4)
     - 6.6e-7
     - 1.2e-5
   * -
     - method 6 set on the element
     - 3.2e-9
     - 5.8e-8
   * - :math:`k_1=0.5`, :math:`k_{0s}=10^{-2}`
     - default (method 2, nodes of Simpson)
     - 3.2e-9
     - 3.1e-7
   * - :math:`k_{1s}=0.5`, :math:`k_0=10^{-2}`
     - default (method 2, nodes of Simpson)
     - 2.3e-9
     - 2.2e-7

With an angle
~~~~~~~~~~~~~

In a quadrupole with an :literal:`angle` and a straight field, the residual of the exact drift acts along the orbit, which enters the body with :math:`p_0=\sin(\alpha/2)` for an angle :math:`\alpha`, i.e. :math:`p(s)=p_0 C(s)-\theta S(s)/l` with :math:`\theta=k_0l` and :math:`C`, :math:`S` the functions of the gradient. The rule of the method above is applied to this orbit: the estimate of the error is the quadrature of :math:`\frac{3}{2}p^2` in the plane of the kick and :math:`\frac{1}{2}p^2` in the other one.

The error of the matrix of one slice of method 2 set on the element (reference particle, :math:`l=1`, protons of 450 GeV, no fringe field, :math:`e_1=e_2=0`) is :math:`\alpha^2` times the coefficient below, at :math:`\alpha=5` mrad, measured against a Runge-Kutta integration of the straight Hamiltonian along the chord, independent of MAD-NG. The last column is the angle up to which the rule keeps the method 2, with the nodes of Simpson (0.1 mrad steps):

.. list-table::
   :header-rows: 1
   :widths: 20 25 25 30

   * - :math:`k_1` [m\ :math:`^{-2}`]
     - :math:`k_0l/\alpha`
     - coefficient
     - method 2 up to [mrad]
   * - :const:`0.5`
     - :const:`1`
     - :const:`0.1107`
     - :const:`16.4`
   * -
     - :const:`0`
     - :const:`0.0228`
     - :const:`36.2`
   * - :const:`-0.5`
     - :const:`1`
     - :const:`0.1356`
     - :const:`14.8`
   * -
     - :const:`0`
     - :const:`0.0425`
     - :const:`26.5`

The largest difference of :math:`x`, :math:`p_x`, :math:`y` and :math:`p_y` at the exit of the element with the default settings (one slice, the same element with :math:`k_0l=\alpha`), over the starting points :math:`0` and :math:`(x,p_x,y,p_y)=(10^{-3}, 2\cdot 10^{-4}, -10^{-3}, 10^{-4})` with :math:`p_t=0` and :math:`10^{-3}`, from the same integration is:

.. list-table::
   :header-rows: 1
   :widths: 20 25 25 30

   * - :math:`k_1` [m\ :math:`^{-2}`]
     - :math:`\alpha` [mrad]
     - method of the rule
     - largest difference
   * - :const:`0.5`
     - :const:`1`
     - :const:`2` (Simpson)
     - :const:`8.0e-12`
   * -
     - :const:`20`
     - :const:`4`
     - :const:`2.3e-8`
   * -
     - :const:`100`
     - :const:`6`
     - :const:`2.0e-8`
   * - :const:`-0.5`
     - :const:`1`
     - :const:`2` (Simpson)
     - :const:`2.1e-12`
   * -
     - :const:`20`
     - :const:`4`
     - :const:`1.9e-8`
   * -
     - :const:`100`
     - :const:`6`
     - :const:`1.8e-8`

With 16 slices of method 8, the difference is at most :const:`1.7e-15`, for these and for :math:`l=0.7`, :math:`k_1=0.161` at the same angles. For a gradient or a kick that is not in the plane of the angle (:literal:`k1s`, :literal:`k0s`), the estimate is an upper bound, hence the method can be higher than needed.

.. _sec.dynmap.quadh:

Curved quadrupole
~~~~~~~~~~~~~~~~~

A quadrupole with an :literal:`angle` and :literal:`straight_field=false` is tracked as an :var:`sbend` or with the fast map (see :ref:`Body maps <sec.dynmap.body>`), according to its attribute :literal:`fastmap`:

- :const:`nil` (default): the fast map is used if, without :literal:`method` on the element and for an even numerical method of the command, the quadrupole has no skew component and no component beyond the gradient, the :var:`sbend` needs a method at least two methods above the one of the fast map (:const:`6` or :const:`8`, i.e. a phase :math:`\sqrt{|k_1|\,l}\,w` above 0.18 or 0.5 with :math:`w` the weight of the longest slice, see :ref:`Minimum order <sec.intrg.minorder>`), and the estimated error of the fast map is below the one of the :var:`sbend` on its matrix and on its second order (chromaticity). The estimate is the quadrature error of the terms left to the kicks, at the reference amplitude of 1 mm and for a momentum deviation of :math:`10^{-3}`. With the method :const:`2` of the command, the method of the fast map is :const:`2` for a phase between 0.18 and 0.5 (small angles only), and the first of :const:`2` and :const:`4` above 0.5. The choice is the same for the particles and for the damaps of order 1 and 2;
- :const:`true`: the fast map is used, with the method of the command or of the element, with a numerical method of the command raised to :const:`4` at least for the damaps of order 2 and by the multipoles, see :literal:`method` in :doc:`track <mad_cmd_track>`;
- :const:`false`: the :var:`sbend` is used.

The model :literal:`'DKD'` and the damaps with variables of order above 2 always use the :var:`sbend`.

The following table gives the largest difference of :math:`x, p_x, y, p_y` at the exit and of the elements of the linear map of the axis (:math:`l=1`, :math:`k_0=\alpha/l`, protons of 450 GeV, no fringe fields, :math:`e_1=e_2=0`, one slice, command of method 2, over :math:`p_t=0` and :math:`10^{-3}`, the particles starting at :math:`x=10^{-3}`, :math:`p_x=10^{-4}`, :math:`y=2\cdot10^{-3}`, :math:`p_y=-10^{-4}`, the linear map with damaps of order 1) to a Runge-Kutta integration, independent of MAD-NG, of the equations of motion in the curved frame with the field that satisfies the Maxwell equations with :math:`B_y=k_0+k_1x+\frac{1}{2}k_2x^2` in the midplane:

.. list-table::
   :header-rows: 1
   :widths: 18 14 36 16 16

   * - :math:`k_1` [m\ :math:`^{-2}`]
     - :math:`\alpha` [rad]
     - Body
     - coordinates
     - linear map
   * - 0.4
     - 0.01
     - default (fast map, method 4)
     - 2.2e-12
     - 4.5e-10
   * -
     -
     - :literal:`fastmap=true` (method 2)
     - 1.5e-10
     - 1.8e-8
   * -
     -
     - :literal:`fastmap=false` (sbend, method 8)
     - 1.5e-8
     - 1.5e-5
   * - -0.4
     - 0.01
     - default (fast map, method 4)
     - 4.2e-12
     - 5.1e-10
   * -
     -
     - :literal:`fastmap=true` (method 2)
     - 2.0e-10
     - 2.3e-8
   * -
     -
     - :literal:`fastmap=false` (sbend, method 8)
     - 8.4e-9
     - 1.5e-5
   * - 0.25
     - 0.001
     - default (fast map, method 2)
     - 5.6e-12
     - 1.9e-10
   * -
     -
     - :literal:`fastmap=false` (sbend, method 6)
     - 4.6e-8
     - 3.6e-5
   * - -0.25
     - 0.001
     - default (fast map, method 2)
     - 1.9e-11
     - 2.2e-10
   * -
     -
     - :literal:`fastmap=false` (sbend, method 6)
     - 4.1e-8
     - 3.6e-5
   * - 0.2
     - 0.01
     - default (sbend, method 6)
     - 1.9e-8
     - 1.8e-5
   * -
     -
     - :literal:`fastmap=true` (method 2)
     - 3.6e-11
     - 2.0e-8
   * - 0.4, :math:`k_2=3`
     - 0.01
     - default (sbend, method 8)
     - 1.5e-8
     - 1.5e-5
   * -
     -
     - :literal:`fastmap=true` (method 8)
     - 1.6e-11
     - 8.7e-10

With many slices, the :var:`sbend` (32 slices of method 8) and the fast map (16 slices of method 6) agree with this integration to :math:`5.8\cdot10^{-17}` on the coordinates, and to :math:`7.1\cdot10^{-14}` on the linear map (precision of its differentiation), with and without :math:`k_2`.

A ring of 200 such quadrupoles (:math:`l=1`, :math:`\alpha=2\pi/200`, :math:`k_1=\pm 0.5` alternating, protons of 450 GeV, :var:`twiss` with :literal:`chrom=true`, one slice, derivatives per :math:`p_t`) gives:

.. list-table::
   :header-rows: 1
   :widths: 40 15 15 15 15

   * - Body
     - :literal:`q1`
     - :literal:`q2`
     - :literal:`dq1`
     - :literal:`dq2`
   * - default (fast map, method 4)
     - 4.717262
     - 4.609130
     - -3.61193
     - -4.32349
   * - :literal:`fastmap=false` (sbend, method 8)
     - 4.719386
     - 4.611294
     - -3.61894
     - -4.33311
   * - :literal:`fastmap=false`, 8 slices of method 8
     - 4.717262
     - 4.609130
     - -3.61215
     - -4.32345
   * - :literal:`fastmap=true`, 8 slices of method 8
     - 4.717262
     - 4.609130
     - -3.61215
     - -4.32345

The fast map is symplectic to rounding with any multipole: the method :literal:`symperr` of its linear map gives at most :math:`8.1\cdot 10^{-16}`, and :math:`2.4\cdot 10^{-15}` for the :var:`sbend` (:math:`l=1`, :math:`\alpha=0.01`, :math:`k_1=0.5`, :literal:`knl[3]` of 0 and 3, the latter also with :literal:`k1s=0.1`, two slices, protons of 450 GeV, damap of order 1 around :math:`x=10^{-3}`, :math:`y=2\cdot 10^{-3}`).

.. _sec.dynmap.thinlines:

Lines of thin elements
----------------------

The model :literal:`'DKD'` with :literal:`method=2` (no negative drift) composes per slice a drift of half the slice, a kick of the whole slice and a drift of half the slice, hence it can be compared with a line built by hand from drifts and thin multipoles, e.g. to compare with a code that slices the magnets (MAD-X :literal:`MAKETHIN`). The method must be set on the element, since a gradient raises the method of the command (see :ref:`Minimum order <sec.intrg.minorder>`). The comparisons below track a damap of order 3 of protons of 10 GeV at :math:`(x, p_x, y, p_y, p_t) = (2\cdot 10^{-3}, -3\cdot 10^{-4}, 10^{-3}, 2\cdot 10^{-4}, 10^{-3})` through magnets of length :math:`l=2` and angle :math:`\alpha=0.1` without fringe fields, with :math:`N` slices of angle :math:`a=\alpha/N`:

**quadrupole**
	The quadrupole of the model :literal:`'DKD'` is identical, bit for bit, to the line :literal:`drift(l/2N)`, :literal:`multipole{knl={0, k1*l/N}}`, :literal:`drift(l/2N)` per slice, e.g. for :math:`k_1 = 0.05`, :math:`0.5` and :math:`2` and :math:`N = 1` and :math:`4`.

**rbend**
	The :var:`rbend` with :literal:`true_rbend=true` (straight field) is identical, bit for bit, also with :literal:`k1`, to the line :literal:`yrotation(-alpha/2)`, then per slice :literal:`drift(c/2N)`, :literal:`multipole{knl={alpha/l*c/N, k1*c/N}}`, :literal:`drift(c/2N)`, then :literal:`yrotation(-alpha/2)`, where the body is the chord :math:`c = 2\rho\sin(\alpha/2)` and :math:`\rho = l/\alpha`. The survey is the same and only the constant part of :math:`t` differs, by the difference of the reference path lengths :math:`(l-c)/\beta`. The :var:`rbend` without :literal:`true_rbend` is identical, bit for bit, to the :var:`sbend` of pole faces :math:`e_1+\alpha/2` and :math:`e_2+\alpha/2`, for both models.

**sbend**
	The curved drift of the model :literal:`'DKD'` of the :var:`sbend` is the exact polar drift between two radial planes (SPROT of PTC), and its kick is the field of the multipoles weighted by :math:`1+hx`, with the curved fields of PTC for the multipoles beyond the dipole. A line of drifts and thin multipoles reproduces it only for a pure dipole field:

	- the line :literal:`drift(l/2N)`, :literal:`multipole{knl={a}, angle=a, lrad=l/N}`, :literal:`drift(l/2N)` per slice (the slicing of MAD-X) is another splitting along a polygonal reference: the largest difference of the coefficients of its map is :const:`1.8e-3`, :const:`1.1e-4` and :const:`6.7e-6` for :math:`N=1`, :math:`4` and :math:`16` (as :math:`N^{-2}`), and its exit point differs by :const:`1.7e-3` m along the reference for :math:`N=1`;
	- the line :literal:`yrotation(-a/4)`, :literal:`drift(c)`, :literal:`yrotation(a/4)`, :literal:`multipole{knl={a}, angle=a, lrad=l/N}`, :literal:`yrotation(a/4)`, :literal:`drift(c)`, :literal:`yrotation(-a/4)` per slice, with the chord :math:`c = 2\rho\sin(a/4)` of a half slice, gives the map of the :var:`sbend` to the rounding (largest difference of the coefficients :const:`1.8e-15`, :const:`3.6e-15` and :const:`2.1e-14` for :math:`N=1`, :math:`16` and :math:`64`) and the same survey, since the polar drift is exactly a rotation, a straight drift of the chord and a rotation, and the term :math:`-\text{knl}_1^2 x/\text{lrad}` of the thin bend is the weight :math:`1+hx` of the dipole field. Only the constant part of :math:`t` differs, by the arc minus the chords, :math:`2.083\cdot 10^{-4}/\beta` for :math:`N=1`;
	- with a gradient :math:`k_1=0.05`, no line of thin multipoles is equivalent, since the multipole weights only its dipole field by :math:`1+hx` and has straight fields: the orbits differ by :math:`1.4\cdot 10^{-8}` and :math:`1.25\cdot 10^{-8}` at :math:`x=2\cdot 10^{-3}` for :math:`N=16` and :math:`64`, i.e. these are two different magnets at the orders 2 and 3, not a difference of slicing.

The pole faces :literal:`e1` and :literal:`e2` of the bends (rotation of the frame and wedge, applied also without fringe fields) have no thin element equivalent.

.. _sec.dynmap.verif:

Verification against first principles
-------------------------------------

The maps of the bodies are compared with two computations independent of MAD-NG and of PTC: the analytic helix in a uniform field, with straight drifts to the pole faces, for the bends and the solenoid; and the integration of the Lorentz force :math:`d\vec{p}/ds = (\epsilon\,\vec{e} + \vec{p}\times\vec{b})/p_z`, with the kinetic momenta, the normalized fields :math:`\vec{b}=q\vec{B}/P_0` and :math:`\vec{e}=q\vec{E}/(P_0c)` and the energy :math:`\epsilon=E/(P_0c)`, by a Runge-Kutta scheme of order 4 in 44-digit arithmetic, converged to :math:`10^{-18}`. The particle is a proton of 10 GeV at the large amplitudes :math:`(x, p_x, y, p_y, t, p_t) = (10^{-2}, 2\cdot 10^{-3}, -5\cdot 10^{-3}, 10^{-3}, 0, 10^{-2})`, i.e. 1 cm, 2 mrad and 1% of momentum, chosen to make the nonlinear terms visible. The tables give the largest absolute difference between the coordinates computed by MAD-NG and by the reference at the exit of the body, over the coordinates indicated (lengths in m, momenta in units of :math:`P_0`), with :literal:`fringe=false` on the command :var:`track` for the bends.

The exact maps, used by default, agree with these references to rounding:

.. list-table::
   :header-rows: 1
   :widths: 46 24 15 15

   * - Element
     - Setup of :var:`track`
     - Coordinates
     - :math:`|` MAD-NG :math:`-` reference :math:`|`
   * - :var:`sbend` :math:`l=2`, angle :math:`0.1`, faces :math:`e_1=0.05`, :math:`e_2=-0.03`, :math:`k_0=h` and :math:`k_0=1.1h`
     - default (:literal:`'TKT'`, exact body)
     - :math:`t`
     - :const:`1.3e-15`
   * -
     -
     - transverse
     - :const:`1e-17`
   * - :var:`rbend` :math:`l=2`, angle :math:`0.1`, with and without :literal:`true_rbend`, vs the helix with the faces :math:`e_1=e_2=\alpha/2`
     - default
     - :math:`t`
     - :const:`1.3e-15`
   * -
     -
     - transverse
     - :const:`2e-17`
   * - :var:`solenoid` :math:`l=1`, :math:`k_s=0.5`, hard edge
     - default
     - all
     - :const:`7e-17`
   * - :var:`elseparator` :math:`l=1`, :math:`e_x=50` MV/m
     - default
     - all
     - :const:`3e-16`

The difference on :math:`t` of the bends is the rounding of the time of flight of a body of 2 m. The quadrupole by default (:literal:`'TKT'`, 1 slice, method 2) has an exact linear map, and the nonlinear terms of the exact drift, :math:`p_z = \sqrt{(1+\delta)^2-p_x^2-p_y^2}` beyond the paraxial approximation, are integrated by kicks. The difference between the exit coordinates of MAD-NG and of the reference therefore grows as the cube of the initial amplitudes (all scaled together), and does not depend on :math:`p_t`:

.. list-table::
   :header-rows: 1
   :widths: 28 30 16 26

   * - :var:`quadrupole` :math:`l=1`
     - Amplitudes
     - :math:`|` MAD-NG :math:`-` reference :math:`|`
     - Same, relative to the largest exit coordinate
   * - :math:`k_1=0.5`, default
     - 1 cm, 2 mrad (above)
     - :const:`2.2e-9`
     - :const:`2.3e-7`
   * -
     - 1 mm, 0.2 mrad
     - :const:`2.2e-12`
     - :const:`2.3e-9`
   * -
     - 0.1 mm, 0.02 mrad
     - :const:`2.2e-15`
     - :const:`2.3e-11`
   * - :math:`k_{1s}=0.5` (skew), default
     - 1 cm, 2 mrad (above)
     - :const:`1.3e-8`
     - :const:`1.2e-6`
   * -
     - 1 mm, 0.2 mrad
     - :const:`1.3e-11`
     - :const:`1.2e-8`
   * -
     - 0.1 mm, 0.02 mrad
     - :const:`1.3e-14`
     - :const:`1.2e-10`
   * - :math:`k_1=0.5`, 4 slices of method 6
     - 1 cm, 2 mrad (above)
     - :const:`4.5e-16`
     - :const:`5e-14`

The skew quadrupole is the normal one rotated by 45 degrees: at these initial coordinates the particle has a larger amplitude in its defocusing plane, and the normal quadrupole differs from the reference by :const:`1.0e-8` and :const:`1.5e-8` for the same initial coordinates rotated by :math:`\pm 45` degrees.

The kicks of the multipoles, and the model :literal:`'DKD'`, converge with the number of slices at the order of the method:

.. list-table::
   :header-rows: 1
   :widths: 34 36 14 16

   * - Element
     - Setup of :var:`track`
     - Coordinates
     - :math:`|` MAD-NG :math:`-` reference :math:`|`
   * - :var:`sextupole` :math:`l=0.5`, :math:`k_2=20`
     - default (1 slice, method raised to 4)
     - all
     - :const:`1.6e-7`
   * -
     - 4 slices
     - all
     - :const:`6.0e-10`
   * -
     - 16 slices
     - all
     - :const:`2.4e-12`
   * -
     - 16 slices of method 6
     - all
     - :const:`6e-17`
   * - :var:`sbend` as above, model :literal:`'DKD'`
     - 1 slice
     - :math:`t`
     - :const:`2.0e-3`
   * -
     -
     - :math:`x, p_x`
     - :const:`2.1e-4`
   * -
     - 8 slices of method 6
     - all
     - :const:`1.9e-13`
   * - :var:`quadrupole` as above, model :literal:`'DKD'`
     - 1 slice
     - all
     - :const:`4.3e-4`
   * -
     - 16 slices of method 6
     - all
     - :const:`2.2e-13`

The difference of the sextupole to the reference decreases by a factor 256 per factor 4 of slices, the order 4 of its method. The model :literal:`'DKD'` replaces the body of a bend or of a quadrupole by straight drifts and thin kicks: it is not the default of these elements (it is the default of the :var:`wiggler`, :var:`ackicker` and :var:`wire` only), and at one slice it is a coarse approximation, as a thin-lens lattice, which needs many slices to converge.

The comparison also fixes the conventions: a positive pole face angle delays the field for :math:`x>0` (the :var:`sbend` with :math:`e_1=e_2=\alpha/2` is the :var:`rbend`), and the canonical momenta of the solenoid are :math:`p_x = p_{x,\text{kin}} - k_s y/2` and :math:`p_y = p_{y,\text{kin}} + k_s x/2`, i.e. :math:`\vec{A} = (-k_s y, k_s x, 0)/2` for the field :math:`b_z = k_s`. The linear map of the solenoid is the canonical Larmor matrix of the hard-edge solenoid, i.e. the rotation by :math:`\theta = Kl/(1+\delta)` with :math:`K = k_s/2`, composed with the focusing of strength :math:`K` (:math:`M_{11} = \cos^2\theta`, :math:`M_{12} = \sin\theta\cos\theta/K`, :math:`M_{21} = -K\sin\theta\cos\theta`, :math:`M_{14} = \sin^2\theta/K`, ...): the elements of the linear map of MAD-NG differ from this matrix by at most :math:`7\cdot 10^{-16}` for :math:`(l, k_s) = (1, 0.4)`, :math:`(2.5, -1.3)`, :math:`(0.3, 3)` and :math:`p_t = 0` and :math:`10^{-2}`, with or without its fringe fields, which are the identity in canonical coordinates.

The linear maps at the same orbit are symplectic to rounding, :math:`\|M^TJM-J\| \leq 2\cdot 10^{-15}` (Frobenius norm, at the orbit :math:`(10^{-3}, 2\cdot 10^{-4}, -5\cdot 10^{-4}, 10^{-4}, 10^{-3}, 10^{-3})`), for all the kinds of elements: the drift, the quadrupoles (normal, skew, with :literal:`k0`), the multipoles, the bends (with :literal:`k1`, :literal:`k2`, :literal:`h1`, :literal:`h2`, :literal:`hgap`, :literal:`fint`, true parallel), the solenoid, the separator, the RF and crab cavities, the kickers, the wire, the nonlinear lens and the beam-beam. This holds also with the fringe fields :literal:`fringe.comb`, :literal:`fringe.qsad` and :literal:`fringe.rfcav` and with :literal:`frngmax=3`.

Advanced: module
----------------

The module :literal:`MAD.dynmap` provides the maps called by the schemes as :literal:`map(elm, mflw, lw, istp)` with the length weight :literal:`lw` and the step index :literal:`istp`: the drifts and kicks :literal:`strex_drift`, :literal:`strex_kick`, :literal:`strex_kickhs` (straight), :literal:`curex_drift`, :literal:`curex_kick` (curved), :literal:`sbend_thick`, :literal:`sbend_kick`, :literal:`rbend_thick`, :literal:`rbend_kick`, :literal:`bend_thick_ds` (body of D. Sagan, called by the two previous below :math:`10^{-3}` and :math:`10^{-5}` of bending angle), :literal:`quad_thick`, :literal:`quad_kick`, :literal:`quad_thicks`, :literal:`quad_kicks` (skew), :literal:`quad_thickh`, :literal:`quad_kickh` (combined), :literal:`solen_thick`, :literal:`esept_thick`, :literal:`esept_kick`, :literal:`rfcav_kick`, :literal:`rfcav_kickn`, :literal:`acdip_kick`, :literal:`acquad_kick`, :literal:`wire_kick`, :literal:`bbeam_kick`, :literal:`bbeam_kick6D`, :literal:`nllens_kick`, :literal:`linm_thin`, :literal:`genm_thick` and :literal:`genm_thin`; the patches :literal:`xrotation`, :literal:`yrotation`, :literal:`srotation`, :literal:`tilt`, :literal:`translate`, :literal:`changeref`, :literal:`changedir`, :literal:`changenrj`, :literal:`misalign` and :literal:`asmframe`; the fringe fields :literal:`strex_fringe`, :literal:`curex_fringe`, :literal:`solen_fringe`, :literal:`rfcav_fringe`, :literal:`dipeg_fringe` and :literal:`wigl_fringe` (pole faces of the :var:`wiggler`); the fields of the multipoles :literal:`bxby(nmul, knl, ksl, x, y)` and :literal:`bxbyh` (curved); and the *table* :literal:`fringe` of the flags.
