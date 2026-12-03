Radiation
=========
.. _ch.phy.radia:

The :doc:`track <mad_cmd_track>` command with the attribute :literal:`radiate` adds the synchrotron radiation of the particles and of the damaps in the elements with a magnetic field, i.e. the multipoles (including the curved multipoles of the bending elements) and the solenoids of non-zero length (or :literal:`lrad`). The models are adapted from MAD-X (A. Latina, H. Burkhardt). The :doc:`twiss <mad_cmd_twiss>` command with :literal:`radiate=true` gives the equilibrium emittances, and the :doc:`taper <mad_cmd_taper>` command compensates the energy sawtooth, see :doc:`Emittances <mad_cmd_emit>`.

Models
------

The radiation is computed from the field seen by the particle, i.e. the curvature :math:`h` given by the transverse field (relative to its direction) of the multipoles and of the solenoid for the reference momentum, i.e. :math:`h = (1+\delta) h_p` with :math:`h_p` the curvature of its trajectory, and is applied as a kick on :math:`p_t` at each end of each slice for half of the slice, i.e. over the path length :math:`l_h` of the half slice along the direction of the particle, :math:`l_h = \frac{l}{2}(1+h_0 x)/p_z` with :math:`h_0` the curvature of the reference orbit and :math:`p_z = \sqrt{(1+\delta)^2-p_x^2-p_y^2}`, including the wedge of the pole face at the boundaries of the body. The momenta :math:`p_x` and :math:`p_y` are scaled by the ratio of the new and the old :math:`1+\delta`, i.e. the direction of the particle is kept (with the correction of the canonical momenta in a solenoid). The pole face angles of the bending elements are taken into account at the boundaries of the body. The neutral particles (e.g. photons) do not radiate.

**damping**
	The average energy loss given by the Liénard formula

	.. math::

	   dE/ds = \frac{2}{3} r_c m c^2 \beta^3\gamma^4 h_p^2

	for any :math:`\beta`, over the path length :math:`(1+\delta) l_h`, i.e.

	.. math::

	   -\Delta p_t = \frac{2}{3} r_c \gamma_0^3 \beta_0^2 (1+\delta)^2 (1+\beta_0 p_t) h^2 l_h

	with :math:`r_c` the classical radius of the particle (beam attribute :literal:`emrad`), :math:`\beta, \gamma` the relativistic factors of the particle and :math:`\beta_0, \gamma_0` those of the reference. The backward tracking applies the exact inverse of the forward kick. The value :literal:`'average'` and the value :const:`true` are equivalent to :literal:`'damping'`.

	The kicks at the ends of the slices integrate the damping along the body at the order 4 in the slices, with an end correction, see :ref:`Integration of the damping <sec.radia.cor>`.

**quantum**
	The number of photons emitted in the half slice is drawn from a Poisson distribution of mean :math:`a_{\text{phot}}\beta(1+\delta)\,h\,l_h` with :math:`a_{\text{phot}}` the beam attribute :literal:`aphot`, and the energy of each photon is drawn from the synchrotron radiation spectrum of critical energy :math:`\frac{3}{2}\hbar c\beta\gamma^3 h_p`, the loss of :math:`p_t` being the energy of the photon relative to :math:`p_0 c`, i.e. the mean energy loss is the one of :literal:`'damping'` for any :math:`\beta`. The critical energy is multiplied and the number of photons divided by a factor :math:`F(\beta)` (:math:`F=1` for :math:`\beta\to 1`, :math:`F=0.65` for :math:`\beta=0.55`). The implementation uses a polynomial fit to the Schwinger harmonic sum for :math:`F(\beta)`, so the energy-loss variance approximates that of the harmonic spectrum. The photon count is also approximate for :math:`\beta < 1`. The random numbers come from the default generator of the :doc:`random <mad_mod_randnum>` module. The backward tracking gives back the energy of the photons, i.e. it has no exact inverse.

**photon**
	The :literal:`'quantum'` model with the tracking of the emitted photons, added to the tracked objects with a beam of particle :literal:`'photon'` of the energy lost, emitted at the position and with the :literal:`t` of the particle along its direction (:literal:`px`, :literal:`py` of the photon), and lost at the apertures. With :literal:`info>=2`, the emissions are printed.

A trailing :literal:`'+'` (e.g. :literal:`'damping+'`) radiates at the entry of each slice, tracks again the slice from the radiated entry, then radiates at the exit, which is more accurate for thick slices. The damaps support only the :literal:`'damping'` model (an error is raised otherwise), and the tapering (:literal:`taper`) enforces it. With :literal:`info>=3`, the energy lost in each slice is printed, with a warning when more than 2 (resp. 5) photons are emitted in a slice, i.e. when a finer slicing is recommended.

The radiated one-turn map is not symplectic: :var:`twiss` prints its symplectic deviation, and the damping per mode gives the equilibrium emittances from the quantum excitation accumulated along the ring, see :doc:`Emittances <mad_cmd_emit>`.

Orders of magnitude
-------------------

For a beam of energy :math:`E` in the bends of radius :math:`\rho`, the models average to the formulas of Sands. For electrons and positrons, with :math:`E` in GeV and the lengths in m, the energy lost per turn and the critical energy of the photons are

.. math::

   U_0\,[\mathrm{MeV}] = 0.0885\,\frac{E^4}{\rho}, \qquad u_c\,[\mathrm{keV}] = 2.218\,\frac{E^3}{\rho},

and the mean number of photons is :math:`\frac{5\alpha}{2\sqrt 3}\gamma\,\theta = 20.6\,E\,\theta` for a bending angle :math:`\theta` [rad]. The mean energy of a photon is :math:`0.308\,u_c` and its mean square :math:`\langle u^2\rangle = \frac{11}{27}u_c^2`, which gives the quantum excitation of the emittances, see :doc:`Emittances <mad_cmd_emit>`. For protons, the losses are smaller by :math:`(m_e/m_p)^4 = 8.8\cdot 10^{-14}` at the same energy and radius.

Limits
------

- **Elements:** only the magnetic fields of the multipoles and of the solenoids radiate, in the bodies and over :literal:`lrad` for the thin elements. The fringe fields, the electric fields (separators, cavities) and the kicks of the beam-beam and of the wire do not radiate.
- **Field of the slice:** the radiation is computed with the fields at the ends of the slices, hence the gradients need slices: the error is of order 2 in the slices for a quadrupole.
- **Direction of the photons:** the photons follow the direction of the particle, the angle :math:`1/\gamma` of the emission is neglected. The vertical emittance due to this angle is not computed, i.e. the vertical emittance comes from the coupling and the vertical dispersion only.
- **Spectrum:** it is the classical synchrotron spectrum of a constant curvature, i.e. valid for photons of energy much smaller than the energy of the particle, and for bends longer than :math:`\rho/\gamma`. The recoil is one kick per photon of the half slice.
- **Coherence:** the radiation is incoherent.

Examples
--------

The following example compares the energy lost by a positron of 1 GeV in a ring of four bends with the formula :math:`U_0 = C_\gamma E^4/\rho`:

.. code-block:: mad

    local sequence, beam, track in MAD
    local sbend in MAD.element
    local printf in MAD.utility
    local pi in math
    local seq = sequence 'ring' { l=40, refer='entry',
      sbend 'b1' { at= 0, l=5, angle=pi/2 }, sbend 'b2' { at=10, l=5, angle=pi/2},
      sbend 'b3' { at=20, l=5, angle=pi/2 }, sbend 'b4' { at=30, l=5, angle=pi/2},
    }
    seq.beam = beam { particle='positron', energy=1 }
    local mtbl = track { sequence=seq, radiate='damping' }
    local u0 = 8.846e-5*1^4/(5/(pi/2))         -- U0 = Cgamma E^4/rho [GeV]
    printf("%.5e %.5e\n", -mtbl.pt[#mtbl], u0) -- 2.77903e-05 2.77905e-05

.. _sec.radia.cor:

Integration of the damping
--------------------------

The damping kicks at the ends of the slices integrate the damping along the body by the trapezoidal rule, of order 2 in the slices whatever the method. The end correction of Euler-Maclaurin (disabled by the option :literal:`noradcor=true` of :doc:`MAD <mad_prg_mad>`) makes the corrected quadrature of order 4: at first order in the radiation, the correction of a kick is :math:`\Delta z = w\,[f,k]` with :math:`f` the field of the body (curvature and transverse field of the multipoles), :math:`k` the damping per unit length, :math:`[f,k]` their Lie bracket computed from the field and its gradient, and :math:`w = \pm l^2/12` (:math:`+` for the kick before its slice).

For equal-length slices, the corrections on the two sides of each interior boundary have opposite weights and cancel up to second order in the radiation. The implementation skips the canceling corrections at equal-length interfaces. It applies the separate corrections on either side of an unequal interface, where their signed weights differ, and at the two body ends.

It conserves the slopes :math:`p_x/p_z` and :math:`p_y/p_z` (no change of :math:`x`, :math:`y`) and changes :math:`p_x`, :math:`p_y`, :math:`p_t` and :math:`t`. It applies to :literal:`'damping'` and :literal:`'damping+'` (the same correction), also to the solenoid (in the kinetic momenta, with the Larmor rotation of the field :math:`b_z`), not to the thin elements, and the backward tracking removes it by a fixed point (exact inverse, e.g. :math:`1.6\cdot 10^{-15}` on :math:`t` after a forward-backward tracking through an :var:`sbend` with :literal:`k1`).

It changes the damping of the body by about :math:`\phi^2/12`, with :math:`\phi^2 = (k_0^2+k_{0s}^2)l_s^2 + \sqrt{k_1^2+k_{1s}^2}\,l_s^2 + (k_s l_s/2)^2` the phase of the body over the slice :math:`l_s` (dipole field magnitude, including its skew component, gradient, and solenoid focusing), hence it is applied only to the elements with a dipole or solenoid field on the orbit (a quadrupole has no field on the orbit, where the damping and its first derivatives vanish: its correction would change only the damping of second order) and when :math:`\phi^2/12 \geq 10^{-6}` (e.g. a slice of 1 m of a dipole with 3.4 mrad is left unchanged, with 3.5 mrad it is corrected).

With the correction active the slicing error in the first-order damping contribution to the equilibrium emittances is fourth order, see :doc:`Emittances <mad_cmd_emit>`, which matters for the strongly curved bends of small rings (e.g. :literal:`ex` with one slice per bend of :math:`\pi/20`: :math:`10^{-6}` from its limit of many slices, :math:`2.1\cdot 10^{-3}` without the correction; bends of :math:`\pi/4`: :math:`5.4\cdot 10^{-4}` against 5.5%), while the dipoles below the threshold keep the trapezoidal rule, whose relative change of the damping of the body, below :math:`10^{-6}`, is neglected.

Verified properties
-------------------

The radiation of positrons of 3 GeV in a sector bend of 2 m and :math:`\pi/20` (10 slices) was checked against the formulas of the synchrotron radiation:

- **Damping:** the energy loss :math:`-\Delta p_t = 4.68978\cdot 10^{-6}` equals :math:`\frac{2}{3}r_c\gamma^3h^2L` to :math:`4.5\cdot 10^{-6}`.
- **Quantum:** for :math:`2\cdot 10^6` particles (20 seeds of :math:`10^5`), each emitting on average :math:`a_{\text{phot}}\theta = 9.71` photons, the mean loss exceeds the formula by :math:`4.2\cdot 10^{-4}`, with a statistical error of :math:`6.1\cdot 10^{-4}`, and the variance of the loss exceeds the quantum excitation :math:`\frac{55}{24\sqrt{3}}r_c\bar\lambda\gamma^5|h|^3L` (:math:`\bar\lambda = \hbar/mc`) by :math:`2.0\cdot 10^{-3}`, with a statistical error of :math:`1.7\cdot 10^{-3}` (the spread of the seeds divided by :math:`\sqrt{20}`).
- **Quadrupole and solenoid:** the field of a quadrupole and of a solenoid radiates with the curvature it gives to the particle. For positrons of 3 GeV entering a quadrupole of :math:`l=0.05` and :math:`k_1=2` at :math:`x=10^{-3}`, the energy loss equals :math:`\frac{2}{3}r_c\gamma^3\langle h^2\rangle l` with :math:`h = k_1x(s)` along the betatron motion :math:`x(s) = x\cos(\sqrt{k_1}s)`, to :math:`-5.2\cdot 10^{-5}` with 4 slices and :math:`-8.4\cdot 10^{-7}` with 32 slices (order 2 in the slices). Entering a solenoid of :math:`l=1` and :math:`k_s=0.5` on axis with :math:`p_x=10^{-3}`, the constant curvature :math:`h = k_sp_x` of the helix gives the loss :math:`\frac{2}{3}r_c\gamma^3(k_sp_x)^2l` to :math:`4.7\cdot 10^{-7}` for any slicing, the path length of the helix :math:`l/p_z` (:math:`1+5\cdot 10^{-7}`).
- **Compiled maps:** with :literal:`cmap=true`, the damping kick of the damaps is computed by the compiled maps when the element is tracked by them, :literal:`radiate` is :literal:`'damping'` or :literal:`'damping+'`, :literal:`info` is below 3 and the weight of the step is a number. The kick reads the attributes of the element from the flow of the compiled maps, hence the knobs (parameters of the damaps) on the length, the angle, the face angles, :literal:`ks` and the multipoles stay in the compiled maps. Otherwise it is computed in Lua, as for the particles and the models :literal:`'quantum'` and :literal:`'photon'`. Both computations give the same damaps bit for bit, with and without knobs: e.g. for a sector bend with a knob on :literal:`angle` (with :literal:`k1` and :literal:`e1`), or on :literal:`l` and :literal:`e2`, a rectangular bend with a knob on :literal:`e1`, a quadrupole with a knob on :literal:`k1`, a sextupole with a knob on :literal:`k2` and a solenoid with multipoles and a knob on :literal:`ks`, for positrons of 3 GeV, damaps of order 2 with one knob, 3 slices and both directions of tracking, where the derivatives with respect to the knob agree with the centred differences of the particles to :math:`1.2\cdot 10^{-8}`.
- **Direction of the sequence:** for a solenoid carrying a dipole field (:literal:`knl={1e-3}`, :math:`k_s=0.3`), the energy radiated on axis is the same bit for bit in a sequence with :literal:`dir=1` and :literal:`dir=-1`, the longitudinal and the transverse fields following the direction of the element together.

The emittances of equilibrium, the energy loss per turn on the closed orbit and the radiation integrals are checked against the formulas of Sands in :doc:`Emittances <mad_cmd_emit>` and :doc:`Orbit <mad_phy_orbit>`.

Advanced: module
----------------

The module :literal:`MAD.synrad` provides the actions installed by :var:`track` at the slices, :literal:`srad_damp` (single pass), :literal:`srad_dampp` (double pass, :literal:`'+'`) and :literal:`srad_save`, called as :literal:`act(elm, mflw, lw, islc)`. An invalid value of :literal:`radiate` triggers an error.
