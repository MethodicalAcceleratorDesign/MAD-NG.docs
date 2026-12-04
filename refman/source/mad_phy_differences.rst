Differences with MAD-X and PTC
==============================
.. _ch.phy.diff:

This chapter lists the differences of physics between MAD-NG and three other references. Each difference gives its origin, its size and the reason of the choice of MAD-NG.

The names PTC and MADX-PTC are used with a strict meaning in this manual:

- **PTC** (PTC/FPP to be precise) is the library of E. Forest. It is the PTC of the repository :literal:`fpp_book` on GitHub, the only PTC maintained by its author, whose sources are cited here by file and line. With the theory, it is the physics reference of MAD-NG.
- **MADX-PTC** is PTC inside MAD-X, driven through :literal:`ptc_create_universe`, :literal:`ptc_create_layout`, :literal:`ptc_setswitch` and :literal:`ptc_twiss`. It is an older copy of PTC whose results also depend on the conversion of the elements of MAD-X into PTC and on the settings chosen by MAD-X, which are not those of PTC itself. The name MADX-PTC is used everywhere this manual refers to PTC in MAD-X.
- **MAD-X**: its own models and conventions, e.g. the normalization of the strengths and the commands :literal:`twiss` and :literal:`track`. MAD-X is no longer maintained, its last version being 5.09, hence PTC prevails over MADX-PTC. The measurements of MADX-PTC quoted here were done with MAD-X 5.08.01 by the tests of MAD-NG.

A difference can be referenced to both PTC and MADX-PTC when possible. A difference measured with MADX-PTC is attributed to PTC only if its mechanism is found in the sources of PTC, otherwise it is attributed to MADX-PTC. Where MAD-NG differs from PTC, its choice is justified by a computation from first principles independent of both codes, e.g. by the integration of the Lorentz force in a field built from the Maxwell equations, see :ref:`Verification <sec.dynmap.verif>` in :doc:`Dynamic Maps <mad_phy_dynmap>` and the example :literal:`ex-rk-edge` in :doc:`Integrators <mad_phy_integrators>`. The track tests of MAD-NG against MADX-PTC and their reproduction are described in :literal:`tests/utests/twiss_ptc/PTC_DIFFERENCES.md`.

Summary
-------

The following table compares the three codes for each difference, the column MADX-PTC giving what the tests measured with MAD-X 5.08.01, and the column PTC what its sources do. The last column says which one is the most accurate and why, the details being in the sections below.

.. list-table::
   :header-rows: 1
   :widths: 14 22 22 22 20
   :class: longtable

   * - Difference
     - MAD-NG
     - MADX-PTC (measured)
     - PTC (according to its code)
     - Most accurate
   * - Gradient in the wedge of a pole face (bends with :literal:`k1` and :literal:`e1`, :literal:`e2`)
     - Exact kick :math:`k_1\tan e`.
     - Small angle kick :math:`k_1 e`.
     - Small angle kick :math:`k_1 e` (:literal:`MAD8_WEDGE`, on by default).
     - MAD-NG: it matches a soft edge integrated from Maxwell. PTC errs by :math:`2k_1(\tan e - e)` at order 2, e.g. 0.108 for :math:`k_1=1` at 30 degrees.
   * - Gap term of the dipole fringe off momentum (:literal:`fint`, :literal:`hgap`)
     - Decreases as :math:`1/(1+\delta)`.
     - Grows as :math:`1+\delta`.
     - Grows as :math:`p_z \approx 1+\delta`.
     - MAD-NG: it matches a soft edge integrated from Maxwell. All agree on momentum.
   * - Methods 4 and 6 of the thick elements
     - Yoshida schemes, of order 4 and 6.
     - Order 2 only.
     - Simpson and Boole weights, hence order 2 only.
     - MAD-NG: same physics, but its error decreases much faster with the slices.
   * - Multipoles in the curved frame of the bends
     - Full series by default.
     - Truncated to degree 3 for a bend with :literal:`k1` (setting of MAD-X).
     - 11 degrees by default.
     - MAD-NG (adaptive default) and PTC, at the level of rounding. MADX-PTC degrades off axis in strongly curved bends, e.g. :const:`5e-8` on :math:`p_x` at :math:`x=2\cdot 10^{-2}` for :math:`h=0.05`.
   * - Exit fringe of the quadrupoles and kickers with the DKD model
     - Once per edge.
     - Applied twice at the exit.
     - Once per edge, symmetric between entry and exit.
     - MAD-NG and PTC. MADX-PTC is wrong: a short kicker does not cancel.
   * - Thin multipole with an angle (thin bend)
     - Kick between two exact half rotations of the frame.
     - Expanded kick, independent of :math:`p_x` and :math:`p_y`.
     - Thin kick without angle terms (:literal:`KICKTR`): the terms of MADX-PTC come from the conversion of MAD-X.
     - MAD-NG: a chain of thin bends converges to the exact sector bend.
   * - Skew quadrupole with other multipoles
     - Always a thick rotated quadrupole.
     - :literal:`k1s` becomes a field error and :literal:`ksl` is ignored.
     - Not concerned: this is the conversion of MAD-X.
     - MAD-NG: MADX-PTC changes the result by about 9000 times the effect of the other multipoles.
   * - Dipole terms :literal:`k0`, :literal:`k0s` of a quadrupole without angle
     - In the exact map of the quadrupole, with its momentum dependence.
     - :literal:`k0` in the kicks.
     - :literal:`BN(1)` in the kicks when the curvature is zero (:literal:`GETMAT7R`), order 2 in the steps.
     - MAD-NG: at one slice, PTC differs from the integrated Lorentz force by :const:`2.0e-4` on :math:`p_x`, MAD-NG by :const:`1.6e-11` (see below).
   * - Charge of the particles
     - Charge :math:`q` of the particle, or the option :literal:`nocharge` for the MAD-X lattices.
     - Charge 1 by default (:literal:`nocharge=true`).
     - Charge of the particle.
     - Same physics: a convention to set consistently with the lattice.
   * - Quantum excitation of the equilibrium emittances
     - Half-slice excitation in the linear body model (bounded polynomial with Van Loan fallback and quartic Euler-Maclaurin for weak focusing), the damping with its end correction in the elements with a dipole or solenoid field (order 4, or trapezoids with :literal:`noradcor=true`).
     - Same as PTC: equal to MAD-NG without the correction to :const:`2e-7` with 10 steps.
     - Trapezoids: half of the stochastic kick before and after each step, of order 2.
     - MAD-NG: e.g. :literal:`ex` :math:`4\cdot 10^{-7}` from its limit with 4 slices per bend of :math:`\pi/20`, :math:`1.3\cdot 10^{-4}` with the trapezoidal damping (ring of :doc:`Emittances <mad_cmd_emit>`).

MAD-X
-----

**Strengths and charge**
	MAD-X normalizes the strengths by the rigidity :math:`P_0/q` of the beam, i.e. they are the strengths seen by the beam. Its magnetic kicks and its RF cavities ignore the charge (except its sign through :literal:`bv`), while its electrostatic separators, its radiation and its beam-beam use it. MAD-NG normalizes the strengths by the momentum :math:`P_0` of a unit charge and multiplies every kick by the charge of the particle, as PTC. A MAD-X lattice is used unchanged with a beam created with :literal:`option.nocharge=true`, which replaces the particle by its equivalent of charge :const:`1`, see :doc:`beam <mad_gen_beam>` and the section Ions of :doc:`MADX <mad_gen_madx>`.

**Directions**
	The tilts, the :literal:`srotation` and the translations of MAD-NG do not depend on the direction of the elements, as in MAD-X with :literal:`bv=-1`, and neither do the misalignments, see :ref:`Directions and misalignments <sec.elm.directions>`.

**Length of the RBEND**
	MAD-X takes the length of an :literal:`RBEND` as its chord by default (:literal:`RBARC=true`) and converts it to the arc, while MAD-NG takes the length of an :var:`rbend` as the arc, which is the expected behavior of MAD-NG. :literal:`MADX:load` converts the lengths of the :literal:`RBEND` of the sequences only with :literal:`rbarc=true` (default :const:`false`), and never for a :literal:`LINE`, e.g. an :literal:`RBEND` of 2 m and angle 0.2 is 0.17% shorter without the conversion, see :doc:`MADX <mad_gen_madx>`.

**RF multipoles**
	The RF elements of MAD-NG follow the convention of PTC, as MADX-PTC (see below): physical strengths :literal:`knl`, :literal:`ksl` divided by :math:`P_0c` in the map and, by default, the phase of the voltage plus half a turn for all the orders. The :literal:`RFMULTIPOLE` of the tracking of MAD-X (routine :literal:`ttrfmult`) takes normalized strengths and a phase :literal:`pnl` (:literal:`psl`) per order with the sign of a static multipole at the phase :const:`0`, and does not use :literal:`lag` for the multipoles. The :literal:`rfmultipole` of the :literal:`MADX` environment (:expr:`knorm=true`, :literal:`pnl`, :literal:`psl`) follows MAD-X and equals its :literal:`track` to the 10 printed digits on the six coordinates, e.g. for :literal:`volt=8`, :literal:`lag=0.1`, 75 MHz, normal and skew strengths and phases of orders 1 to 3 (MAD-X 5.09.01), and a native :var:`rfmultipole` with the attributes :literal:`pnl`, :literal:`psl` gives the same phases per order.

**Chromaticities**
	MAD-X defines :literal:`dq1` :math:`= \partial Q_1/\partial p_t` (section Conventions of its user guide), as MAD-NG. The derivatives with respect to :math:`\delta` are obtained with :literal:`dpder` of :var:`twiss` or :func:`tw2dp`, i.e. :math:`dq/d\delta = \beta_0\,dq/dp_t` on momentum.

MADX-PTC
--------

These differences come from the conversion and the settings of MAD-X, not from PTC.

**Charge**
	MADX-PTC uses the charge :const:`1` by default (:literal:`ptc_setswitch, nocharge=true`, :literal:`madx_ptc_intstate.f90:47`), and the charge of the beam with :literal:`nocharge=false`.

**Multipoles of the bends**
	:literal:`ptc_create_universe` sets :literal:`sector_nmul` to the highest multipole order of the sequence plus one (:literal:`madx_ptc_module.f90:161`), e.g. :const:`3` for a bend with :literal:`k1`. This truncates the expansion of the multipoles in the curved frame to this degree, while PTC has :literal:`SECTOR_NMUL=11` by default (:literal:`a_scratch_size.f90:212`). MAD-NG reaches the full series by default (:literal:`secnmul=-1`), and its attribute :literal:`secnmul=3` reproduces MADX-PTC. The truncation errors are given in :doc:`Dynamic Maps <mad_phy_dynmap>`, e.g. :const:`5e-8` on :math:`p_x` with three degrees against :const:`4e-17` with the full series for an :var:`sbend` with :math:`k_1` and :math:`k_2` at :math:`x=2\cdot 10^{-2}`.

**Skew quadrupoles**
	MAD-NG combines :literal:`k1` and :literal:`k1s` into the thick map of a rotated quadrupole of strength :math:`\sqrt{k_1^2+k_{1s}^2}` in all cases. MADX-PTC does the same only for a quadrupole without other multipoles: with a sextupole component :literal:`knl={0,0,0.01}`, its :literal:`k1s` becomes a field error and the final :math:`p_x` changes by :const:`6.5e-5`, against :const:`7.1e-9` (the size of the sextupole kick, the same with 1 and 100 slices) in MAD-NG (quadrupole :math:`l=1.5`, :math:`k_1=0.25`, :math:`k_{1s}=-0.2`, particle at :math:`x=3\cdot 10^{-3}`, :math:`p_x=-2\cdot 10^{-4}`, :math:`y=-2\cdot 10^{-3}`, :math:`p_y=3\cdot 10^{-4}`; without other multipoles both codes agree to 12 digits). The attribute :literal:`ksl` of a quadrupole has no effect in MADX-PTC.

**RF multipoles**
	With the same :literal:`knl`, the RF multipoles of the tracking of MAD-X and of MADX-PTC differ in sign, in normalization and in phase, measured with MAD-X 5.09.01 (proton of 450 GeV, 400 MHz, :math:`x=10^{-3}`, :literal:`lag` = 0 and 0.1, :math:`t` = 0 and 0.1 m, in the coordinates :math:`(t, p_t)` of MAD-X): :literal:`track` gives :math:`\Delta p_x = -\text{knl}_2\,x\cos(2\pi\,\text{pnl}_2 - \omega t)` (normalized strength, sign of a static multipole, :literal:`lag` not used), and :literal:`ptc_track` gives :math:`\Delta p_x = +\text{knl}_2\,x\cos(2\pi\,\text{lag} - \omega t)/P_0c`, e.g. :math:`-10^{-6}` and :math:`+2.222227053\cdot 10^{-9}` at :math:`t=0`, :expr:`lag=0`. The accelerating kick :math:`qV\sin(2\pi\,\text{lag} - \omega t)/P_0c` of the cavity is the same in both to all the digits, hence the conversion of the time of PTC is correct, and the multipoles of MADX-PTC follow the same argument as the accelerating kick. This comes from PTC itself (fpp_book, :literal:`Sh_def_kind.f90`, routine :literal:`KICKCAVR`), which kicks :math:`x_5 \leftarrow x_5 - V\sin a` and :math:`p_x \leftarrow p_x - \text{BN}\cos a/P_0c` with the same argument :math:`a`: once its accelerating kick is expressed in the variables of MAD-X, :math:`-\sin a = \sin(2\pi\,\text{lag}-\omega t)` and :math:`-\cos a = \cos(2\pi\,\text{lag}-\omega t)`, while MAD-X converts :literal:`knl` unchanged and :literal:`lag` to :math:`-2\pi\,\text{lag}` (:literal:`madx_ptc_module.f90`). The relative sign of the multipoles and of the accelerating field is a convention, both being independent modes. The :var:`rfmultipole` and the multipoles of the :var:`rfcavity` of MAD-NG follow PTC and equal :literal:`ptc_track` to all the printed digits.

**Exit fringe of the DKD model**
	With the DKD model (:literal:`model=1`), MADX-PTC applies the exit fringe of the quadrupoles and of the kickers twice. For a kicker of vanishing length (:math:`l=10^{-3}`, :math:`b_1=1/6`, :math:`x=0.1`), the entry and exit fringes of the same field must cancel. Instead, the net change of :math:`x` is :math:`b_1x^2/8 = 2.08\cdot 10^{-4}`: the exit alone gives :math:`4.18\cdot 10^{-4}`, twice the expected value. The TKT model agrees with MAD-NG to :const:`1.4e-14` with the fringe fields. PTC applies one fringe per edge for this model, symmetric between the entry and the exit (:literal:`fringe_STRAIGHTr`, :literal:`Sh_def_kind.f90:1753`), as MAD-NG, hence the doubling comes from MADX-PTC.

**Thin multipole with an angle**
	For a thin :var:`multipole` with an angle, MADX-PTC gives :math:`p_x \leftarrow p_x - B_y + k_{n0}(1+\delta) - k_{n0}^2 x/l_{\text{rad}}`, independent of the incoming :math:`p_x` and :math:`p_y`, and the attribute :literal:`angle` itself does not change the orbit. The thin kick of PTC (:literal:`KICKTR`, :literal:`Sh_def_kind.f90:4939`) is the plain kick of the multipoles, without these terms of angle, hence they come from the conversion of MAD-X. They have the form of the expanded Hamiltonian of PTC (:literal:`KICKR`, branch :literal:`exact=false`, :literal:`Sh_def_kind.f90:6374`). MAD-NG applies the kick between two exact half rotations of the frame, the symmetric splitting of the exact thin bend, with the :math:`p_z` of the full momentum. The two maps differ by :math:`O(\alpha^3)`, e.g. by :math:`10^{-4}` on :math:`R_{26}=0.2169` for :math:`\alpha=0.075` and a proton of 1 GeV, and a chain of :math:`N` thin bends of MAD-NG converges to the exact sector bend as :math:`1/N^2` (linear map of a bend of 1.5 m and 0.075: largest difference 1.2e-2, 1.2e-4 and 2.9e-5 for 1, 10 and 20 thin bends), see :doc:`Dynamic Maps <mad_phy_dynmap>`.

**Versions**
	The results of MADX-PTC changed between MAD-X 5.05.02 and 5.08.01, e.g. up to :const:`0.26` on a kicker and :const:`1.3e-3` on the bends with :literal:`k1`, :literal:`k1s` and fringe fields. The references of the tests of MAD-NG were regenerated with 5.08.01 (masses of CODATA 2018).

PTC
---

These differences come from the code of PTC itself.

**Gradient in the wedge of a pole face**
	For a bend with :literal:`k1` and a pole face angle :math:`e`, PTC applies in the frame of the face the kick :math:`p_x \leftarrow p_x + k_1e\,(x^2-y^2)` and :math:`p_y \leftarrow p_y - 2k_1e\,xy`, i.e. the small angle limit of MAD8. With the multipole fringe, the coefficients become :math:`1.25e` and :math:`0.75e` (:literal:`MAD8_WEDGE=.TRUE.` by default, :literal:`Sh_def_kind.f90:136`; :literal:`WEDGE_COEFF`, :literal:`Sn_mad_like.f90:3377`; :literal:`fringe_TEAPOTr`, :literal:`Sh_def_kind.f90:14039`). MAD-NG uses the hard-edge limit exact in :math:`e`, i.e. :math:`k_1\tan e\,(x^2-y^2)` and :math:`-2k_1\tan e\,xy` in the frame of the body, which is :math:`k_1\sin e\,(\cos^2 e\,x^2 - y^2)` in the frame of the face, and :math:`\cos^2 e + 1/4`, :math:`3/4` with the multipole fringe. The coefficients differ by :math:`O(e^3)`, :math:`\frac{7}{6}e^3` on :math:`x^2` and :math:`e^3/6` on :math:`y^2`. The soft edge integrated from the Maxwell equations converges to the law of MAD-NG as :math:`w^2`, while the small angle limit keeps the error :math:`2k_1(\tan e - e)` at the order 2, e.g. :const:`0.108` for :math:`k_1=1` at 30 degrees (example :literal:`ex-rk-edge`). The coefficients of the order 2 of the map of the face of MAD-NG (:math:`k_1=1`, without dipole field) follow :math:`k_1\tan e` to :math:`4\cdot 10^{-16}` (relative) from :math:`e=10^{-12}` to 1.4 rad, and to :math:`1.3\cdot 10^{-13}` at 89 degrees. Near 90 degrees, where the pole face becomes parallel to the beam, the particles cannot pass, e.g. a particle at :math:`x=10^{-2}` is lost from 89.9 degrees (:literal:`status='lost'`). The pole face angles :math:`|e| \geq \pi/2` are refused with an error when :var:`track` enters the element, see :var:`e1` in :doc:`Elements <mad_gen_elements>`.

**Finite gap of the dipole fringe**
	The term of the fringe of finite extent :math:`2\,\text{hgap}\cdot\text{fint}` is proportional to :math:`p_z` in PTC (:literal:`FRINGE_dipoleR`, :literal:`Sh_def_kind.f90`), i.e. it grows as :math:`1+\delta`. In MAD-NG it is proportional to :math:`1/(1+\delta)`, as given by the integration of the Lorentz force through a soft fringe, the angle of the fringe following the curvature :math:`h/(1+\delta)` of the particle. Both agree on momentum, and their ratio is :math:`(1+\delta)^2` off momentum. E.g. for an :var:`sbend` with :math:`l=1.5` m, angle :math:`0.075`, :literal:`fint=0.8` and :literal:`hgap=0.05`, a proton of 1 GeV at :math:`y=10^{-2}` gets :math:`p_y` kicks from the gap term of :const:`3.9937e-6`, :const:`3.883e-6` and :const:`3.515e-6` in MAD-NG for :math:`p_t = 0`, :const:`0.01` and :const:`0.05`. MADX-PTC gives :const:`4.108e-6` and :const:`4.542e-6` off momentum, see :doc:`Dynamic Maps <mad_phy_dynmap>`. The integration of the Lorentz force through a soft edge of width :math:`w` with :literal:`fint` :math:`= w/(4\,\text{hgap})` (example :literal:`ex-rk-edge`, :literal:`bend-edge.mad`) settles it. The residual of order 2 of the map of MAD-NG, which contains the coefficient of :math:`y\,p_t` in :math:`p_y`, vanishes as :math:`w^2` without :literal:`k1`, e.g. :const:`1.122e-3` and :const:`2.822e-4` for :math:`w = 0.02, 0.01` at 30 degrees. This would not happen with the law in :math:`1+\delta`.

**Integration methods of the thick elements**
	The methods 4 and 6 of the TKT model of PTC (:literal:`INTER_KTK`, :literal:`Sh_def_kind.f90:8305`) apply between equal thick steps the kicks of the weights of Simpson :math:`(1,4,1)/6` and of Boole :math:`(7,32,12,32,7)/90`. These weights improve the quadrature of the kicks, not the splitting. Since all the coefficients are positive, the theorem of Sheng and Suzuki limits the order of the splitting to 2, and these methods are of order 2 in the number of slices. The schemes of MAD-NG are the schemes of Yoshida of the orders 2, 4, 6 and 8, which have negative steps and converge at their nominal order, see :doc:`Integrators <mad_phy_integrators>`. Hence, for the methods 4 and 6, MAD-NG and MADX-PTC differ by the truncation error of the scheme of order 2 of PTC, which decreases as the square of the number of slices.

**Dipole terms of a quadrupole**
	The dipole terms :literal:`k0` and :literal:`k0s` of a quadrupole without angle are in the exact map of MAD-NG, see :ref:`Body maps <sec.dynmap.body>`. PTC puts :literal:`BN(1)` in this map only in proportion to the curvature :literal:`B0` (:literal:`OMEGA2=BN(2)+B0*BN(1)` in :literal:`GETMAT7R`), hence in the kicks of a straight quadrupole, with an error of order 2 in the steps. The following table gives the difference on :math:`p_x` between each code and the integration of the Lorentz force at the exit of a quadrupole (:math:`l=1`, :math:`k_1=0.5`, :math:`k_0=10^{-2}`, no fringe field, :math:`p_x=-9.502\cdot 10^{-3}` at the exit, the largest difference of the default being 2.7e-9 on :math:`x`) for a proton of 10 GeV starting at :math:`x=-y=10^{-3}`, :math:`p_x=2p_y=2\cdot 10^{-4}`, :math:`p_t=10^{-2}`:

	.. list-table::
	   :header-rows: 1
	   :widths: 40 34 26

	   * - Code
	     - Integration
	     - \|code - Lorentz force\| on :math:`p_x`
	   * - PTC (fpp_book, exact model, matrix-kick-matrix)
	     - method 2, 1 step
	     - 2.0e-4
	   * -
	     - method 2, 64 steps
	     - 4.8e-8
	   * -
	     - method 6, 64 steps
	     - 4.1e-10
	   * - MAD-NG
	     - default (1 slice, method 2 with the nodes of Simpson)
	     - 1.6e-9
	   * -
	     - 4 slices
	     - 4.6e-12
	   * -
	     - method 6 set on the element, 1 slice
	     - 1.6e-11
	   * -
	     - method 6 set on the element, 4 slices
	     - 2.9e-15

**Quantum excitation of the emittances**
	PTC applies half of the stochastic kick of the envelope before and after each integration step (:literal:`radiate_2_probe` with :literal:`FAC=0.5`, :literal:`Sh_def_kind.f90:35095` and :literal:`35110`), i.e. the trapezoidal rule, whose error on the equilibrium emittance is of order 2 in the steps. MAD-NG integrates the excitation exactly over each half slice with the linear map of the body (method of Van Loan), and adds the end correction of Euler-Maclaurin to the damping of the map in the elements with a dipole or solenoid field, which makes the emittances of order 4. At equal slicing it is closer to the limit, e.g. with 4 slices per bend of :math:`\pi/20`, :literal:`ex` differs from its limit of many slices by :math:`4\cdot 10^{-7}` with the correction of the damping and by :math:`1.3\cdot 10^{-4}` without (:literal:`noradcor=true`), see :doc:`Emittances <mad_cmd_emit>`.

Common to MAD-NG and PTC
------------------------

**Chromaticities**
	The fifth variable of PTC is :math:`p_t` with :literal:`time=true` and :math:`\delta` otherwise (:literal:`FRINGE_dipoleR`), hence its chromaticities are per :math:`p_t` with :literal:`time=true`, as in MAD-NG.

**Resonance driving terms**
	PTC (:literal:`cgetpb`, :literal:`Ci_tpsa.f90:4619`) and MAD-NG build the generating function of the vector field in the same descriptor of GTPSA, multiplying each field component by its conjugate variable, hence a term of degree :math:`n` needs a map of order :math:`n` in both codes, see :ref:`Orders of the Map <sec.nform.orders>`.
