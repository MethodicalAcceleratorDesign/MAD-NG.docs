Introduction
============
.. _ch.phy.intro:

This part describes the physics implemented by the commands: the reference systems, the coordinates and the equations of motion (this chapter), the maps of the elements used by the survey (:doc:`Geometric Maps <mad_phy_geomap>`) and by the tracking (:doc:`Dynamic Maps <mad_phy_dynmap>`), their integration (:doc:`Integrators <mad_phy_integrators>`), the closed orbit (:doc:`Orbit <mad_phy_orbit>`), the optical functions (:doc:`Optics <mad_phy_optics>`), the normal forms (:doc:`Normal Forms <mad_phy_nforms>`), the misalignments (:doc:`Misalignments <mad_phy_alignments>`), the aperture (:doc:`Aperture <mad_phy_aperture>`) and the synchrotron radiation (:doc:`Radiation <mad_phy_radiation>`). The differences with the other codes are in :doc:`Differences with MAD-X and PTC <mad_phy_differences>`.

.. _sec.phy.lrs:

Local reference system
----------------------

The local reference system :math:`(x, y, s)` follows the reference orbit: :math:`s` is the curvilinear abscissa along the reference orbit, :math:`x` is the horizontal axis, pointing outward of the ring for a bend of positive angle, and :math:`y` is the vertical axis, such that :math:`(x, y, s)` is right-handed. The bending elements curve the reference orbit in the plane :math:`(x, s)` of their tilted frame. The particles are tracked in this system with the canonical coordinates described in :ref:`Coordinates <sec.phy.coord>`.

.. figure:: fig/phys_refsys_loc.jpg
	:name: fig-phy-lrs
	:align: center

	Local Reference System

.. _sec.phy.grs:

Global reference system
-----------------------

The global reference system :math:`(X, Y, Z)` is a fixed Cartesian system where the :doc:`survey <mad_cmd_survey>` command places the local reference system by its position :math:`V = (X, Y, Z)` and its orientation matrix :math:`W`, whose columns are the axes :math:`x`, :math:`y` and :math:`s` in the global system. The orientation is given by the three angles :math:`\theta` (azimuth, rotation around :math:`Y`), :math:`\phi` (elevation) and :math:`\psi` (roll, rotation around :math:`s`), with

.. math::

   W = R_y(\theta) R_x(-\phi) R_z(\psi),

i.e. :expr:`W = matrix(3):rotzxy(-phi, theta, psi)`, as in MAD-X. The survey starts from the initial position :literal:`X0` and orientation :literal:`A0` (or :literal:`W0`) of its command, :math:`(0,0,0)` by default, i.e. the reference orbit starts along :math:`Z`.

.. figure:: fig/phys_refsys_glo.jpg
	:name: fig-phy-grs
	:align: center

	Global Reference System showing the global Cartesian system (:math:`X, Y, Z`) in black and the local reference system (:math:`x, y, s`) in red after translation (:math:`X_i , Y_i, Z_i`) and rotation (:math:`\theta_i,\phi_i, \psi_i`). The projections of the local reference system axes onto the	horizontal :math:`ZX` plane of the Cartesian system are figured with blue dashed	lines. The intersections of planes :math:`ys`, :math:`xy` and :math:`xs` of the local reference system with the horizontal :math:`ZX` plane of the Cartesian system are figured in green dashed lines.

.. _sec.phy.coord:

Coordinates
-----------

The independent variable is :math:`s`, and the six canonical coordinates of a particle are

====================  ==========  ================================================================================
Coordinate            Unit        Definition
====================  ==========  ================================================================================
:math:`x`, :math:`y`  m           transverse positions in the local reference system
:math:`p_x, p_y`      1           transverse canonical momenta divided by the reference momentum :math:`P_0`
:math:`t`             m           :math:`s/\beta_0 - cT`, with :math:`T` the time of flight
:math:`p_t`           1           :math:`(E-E_0)/(P_0c)`, the energy deviation divided by :math:`P_0c`
====================  ==========  ================================================================================

The reference values :math:`P_0`, :math:`E_0` and :math:`\beta_0` are those of the :doc:`beam <mad_gen_beam>`. A particle that arrives earlier than the reference particle has :math:`t>0`. With :literal:`totalpath=true`, the term :math:`s/\beta_0` is not added, i.e. :math:`t=-cT`. The relative momentum deviation :math:`\delta = P/P_0-1` and the longitudinal kinetic momentum in a field-free region are

.. math::

   1+\delta = \sqrt{1 + 2p_t/\beta_0 + p_t^2}, \qquad p_z = \sqrt{(1+\delta)^2 - p_x^2 - p_y^2}.

The slopes of the trajectory are :math:`x' = p_x/p_z` and :math:`y' = p_y/p_z`, hence :math:`p_x` is not the angle :math:`x'` of the particle. On momentum, :math:`dp_t = \beta_0\,d\delta`, and the attribute :literal:`deltap` of the commands gives :math:`\delta`.

.. _sec.phy.hamilton:

Equations of motion
-------------------

The motion in the fields of the elements derives from the Hamiltonian

.. math::

   H = \frac{p_t}{\beta_0} - (1+hx)\left[\sqrt{1+\frac{2p_t}{\beta_0}+p_t^2-(p_x-q\,a_x)^2-(p_y-q\,a_y)^2} + q\,a_s\right],

where :math:`h` is the curvature of the reference orbit, :math:`q` the charge of the particle in units of the positive elementary charge :math:`e`, and :math:`\vec{a} = e\vec{A}/P_0` the normalized vector potential. The square root is not expanded: the maps are exact in the transverse momenta and in the energy, and they hold for any velocity. The Hamiltonians of the elements are the following, for :math:`q=1` and without the term :math:`p_t/\beta_0`:

.. list-table::
   :header-rows: 1
   :widths: 26 74

   * - Element
     - Hamiltonian
   * - drift
     - :math:`-p_z`
   * - straight magnet
     - :math:`-p_z + \mathrm{Re}\sum_n (k_n+ik_{sn})(x+iy)^{n+1}/(n+1)!`
   * - sector bend
     - :math:`-(1+hx)\,p_z + k_0(x+hx^2/2)`
   * - solenoid
     - :math:`-\sqrt{(1+\delta)^2-(p_x+k_sy/2)^2-(p_y-k_sx/2)^2}`
   * - electrostatic separator
     - :math:`-\sqrt{(1/\beta_0+p_t+e_xx+e_yy)^2-1/(\beta_0\gamma_0)^2-p_x^2-p_y^2}`
   * - RF cavity
     - :math:`-p_z - (V/l\omega P_0c)\cos[\phi-\omega t+\omega(s-l/2)/\beta_0]`

where :math:`(e_x, e_y) = e(E_x, E_y)/(P_0c)` is the normalized electric field, and :math:`V`, :math:`l`, :math:`\omega=2\pi f/c` and :math:`\phi=2\pi\,\text{lag}` are the voltage, length, frequency and phase of the cavity, and :math:`s` is measured from its entry: the time runs in the body (total path) and the reference particle sees the phase :math:`\phi` at the centre. With :literal:`no_cavity_totalpath=true`, the phase is :math:`\phi-\omega t`. The canonical momenta differ from the kinetic momenta only inside the solenoids, and the energy :math:`p_t` includes the electrostatic potential inside the separators. The bodies whose Hamiltonian is solved exactly (drift, dipole, solenoid, separator) use this solution. The others are split into exact parts composed by a symplectic scheme, see :doc:`Dynamic Maps <mad_phy_dynmap>` and :doc:`Integrators <mad_phy_integrators>`.

.. _sec.phy.signs:

Strengths, charge and signs
---------------------------

The strengths are normalized by the momentum :math:`P_0` for a unit charge,

.. math::

   k_n = \frac{e}{P_0}\,\frac{\partial^n B_y}{\partial x^n}, \qquad k_{sn} = \frac{e}{P_0}\,\frac{\partial^n B_x}{\partial x^n}, \qquad
   b_y + i\,b_x = \sum_n (k_n + i k_{sn})\frac{(x+iy)^n}{n!},

and the kicks are multiplied by the charge :math:`q` of the particle and by the length:

.. math::

   \Delta p_x = -q\,l\,b_y, \qquad \Delta p_y = +q\,l\,b_x.

Hence, for a positive charge:

- a positive :literal:`k0` bends toward :math:`-x`, as a positive :literal:`angle` of the reference orbit;
- a positive :literal:`k1` focuses in :math:`x` and defocuses in :math:`y`;
- a positive :literal:`k1s` gives a positive :math:`p_y` to a particle at :math:`x>0`;
- a positive :literal:`kick` of an :var:`hkicker` (:var:`vkicker`) increases :math:`p_x` (:math:`p_y`);
- a positive :literal:`ex` (:literal:`ey`) of an :var:`elseparator` increases :math:`p_x` (:math:`p_y`);
- a thin cavity gives :math:`\Delta p_t = qV\sin(2\pi\,\text{lag}-\omega t)/(P_0c)`.

All these effects change sign with the charge, e.g. an electron in the lattice of a proton beam is bent away from the reference orbit by a positive :literal:`angle` whose field :literal:`k0` follows the angle. The angle itself, i.e. the geometry, does not depend on the beam. For the lattices written with the strengths seen by the beam (MAD-X), see :literal:`nocharge` in :doc:`beam <mad_gen_beam>`. The directions of tracking and of the sequences are described in :ref:`Directions and misalignments <sec.elm.directions>`.

.. _sec.phy.limits:

Hypotheses and limits
---------------------

The maps rely on the following hypotheses:

- **Forward motion:** the particles go forward along :math:`s`, i.e. :math:`p_x^2+p_y^2 < (1+\delta)^2`. The coordinates of the others are undefined (nan), and they are lost at the next aperture check.
- **Body fields:** the field of a body does not depend on :math:`s` (except the poles of the :var:`wiggler`) nor on the time (except the RF fields and the turn of the AC kickers). It satisfies the Maxwell equations in the straight elements and, with the curved multipoles, in the bends.
- **Edges:** the variation of the field at the ends is described by hard-edge fringe maps, with a finite extent for the dipoles and the solenoids. The maps of the dipoles and of the multipoles are expansions in the strength, unlike those of the bodies, and they are not applied to all the elements by default, see :ref:`Fringe fields <sec.dynmap.fringe>`. Adjacent elements do not overlap.
- **RF fields:** the energy kick does not depend on the transverse position, except through the Bessel terms and the fringe fields.
- **Single particle:** there is no space charge, no wake field, no impedance and no intrabeam scattering. The :var:`beambeam` is weak-strong, with a 4D Gaussian opposite beam.
- **Radiation:** it is classical, or quantum with the photons emitted along the direction of the particle, see :doc:`Radiation <mad_phy_radiation>`.
- **Spin:** it is not tracked.

Verified properties
-------------------

- **Equations of motion:** the Hamiltonians of the table, integrated numerically from the coordinates :math:`(2\cdot 10^{-3}, -3\cdot 10^{-3}, 10^{-3}, 2\cdot 10^{-3}, 10^{-2}, 5\cdot 10^{-3})` by a fourth order Runge-Kutta scheme (protons of 2 GeV, 2000 steps, 4000 for the cavity), give the coordinates of :var:`track` (:literal:`nslice=100`, order 8, no fringe fields) within :math:`4\cdot 10^{-13}` (m or rad) after a drift of 2 m, and 1 m of a quadrupole with :math:`k_1=0.5` and :math:`k_{1s}=0.3`, a sextupole with :math:`k_2=50` and :math:`k_{2s}=20`, a sector bend of 0.1 rad with :math:`k_0=0.11`, a solenoid with :math:`k_s=0.7`, a separator of 3 and -2 MV/m, and a cavity of 5 MV, 400 MHz and lag 0.1.
- **Local system:** along a survey with tilted bends and rotations starting from :math:`(\theta, \phi, \psi) = (0.5, 0.1, -0.2)`, the columns of :math:`W` satisfy :math:`x \times y = s` to :math:`3.3\cdot 10^{-16}`, i.e. :math:`(x, y, s)` is right-handed. The direction of the motion in the drifts equals the column :math:`s` to :math:`3.3\cdot 10^{-16}`.
- **Orientation of x:** the middle of a bend of 2 m and angle 0.4 is at :math:`x = -0.0997` m of its entry frame. The orbit bends toward :math:`-x` and the centre of curvature is at :math:`-x`, i.e. :math:`x` points outward of a ring of positive angles.
- **Angles:** :math:`\theta` increases toward :math:`+X` and :math:`\phi` is positive for a reference orbit going up (:math:`+Y`). The matrices :math:`R_y(\theta)`, :math:`R_x(-\phi)` and :math:`R_z(\psi)` are the matrices :math:`\Theta`, :math:`\Phi` and :math:`\Psi` of MAD-X (section Conventions of its user guide), see also the signs in :doc:`Geometric Maps <mad_phy_geomap>`.
