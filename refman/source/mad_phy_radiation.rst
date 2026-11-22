Radiation
=========
.. _ch.phy.radia:

The :doc:`track <mad_cmd_track>` command with the attribute :literal:`radiate` adds the synchrotron radiation of the particles and of the damaps in the elements with a magnetic field, i.e. the multipoles (including the curved multipoles of the bending elements) and the solenoids of non-zero length (or :literal:`lrad`). The models are adapted from MAD-X (A. Latina, H. Burkhardt). The :doc:`twiss <mad_cmd_twiss>` command with :literal:`radiate=true` gives the equilibrium emittances, and the :doc:`taper <mad_cmd_taper>` command compensates the energy sawtooth, see :doc:`Emittances <mad_cmd_emit>`.

Models
------

The radiation is computed from the field seen by the particle, i.e. the curvature :math:`h` of its trajectory given by the transverse field (relative to its direction) of the multipoles and of the solenoid, and is applied as a kick on :math:`p_t` at each end of each slice for half of the slice, i.e. over the path length :math:`l_h` of the half slice along the direction of the particle, :math:`l_h = \frac{l}{2}(1+h_0 x)/p_z` with :math:`h_0` the curvature of the reference orbit and :math:`p_z = \sqrt{(1+\delta)^2-p_x^2-p_y^2}`, including the wedge of the pole face at the boundaries of the body. The momenta :math:`p_x` and :math:`p_y` are scaled by the ratio of the new and the old :math:`1+\delta`, i.e. the direction of the particle is kept (with the correction of the canonical momenta in a solenoid). The pole face angles of the bending elements are taken into account at the boundaries of the body. The neutral particles (e.g. photons) do not radiate.

**damping**
	The average energy loss :math:`\Delta p_t = \frac{2}{3} r_c \gamma_0^3 (1+p_t)^3 h^2 l_h` with :math:`r_c` the classical radius of the particle (beam attribute :literal:`emrad`) and :math:`\gamma_0` the reference relativistic factor. The backward tracking applies the exact inverse of the forward kick. The value :literal:`'average'` and the value :const:`true` are equivalent to :literal:`'damping'`.

**quantum**
	The number of photons emitted in the half slice is drawn from a Poisson distribution of mean :math:`a_{\text{phot}}(1+\delta)\,h\,l_h` with :math:`a_{\text{phot}}` the number of photons per radian (beam attribute :literal:`aphot`), and the energy of each photon is drawn from the synchrotron radiation spectrum of critical energy :math:`\frac{3}{2}\hbar c\gamma^3 h` (:math:`\gamma` of the particle), the loss of :math:`p_t` being the energy of the photon relative to the energy of the particle. The random numbers come from the default generator of the :doc:`random <mad_mod_randnum>` module. The backward tracking gives back the energy of the photons, i.e. it has no exact inverse.

**photon**
	The :literal:`'quantum'` model with the tracking of the emitted photons, added to the tracked objects with a beam of particle :literal:`'photon'` of the energy lost, emitted at the position and with the :literal:`t` of the particle along its direction (:literal:`px`, :literal:`py` of the photon), and lost at the apertures. With :literal:`info>=2`, the emissions are printed.

A trailing :literal:`'+'` (e.g. :literal:`'damping+'`) radiates at the entry of each slice, tracks again the slice from the radiated entry, then radiates at the exit, which is more accurate for thick slices. The damaps support only the :literal:`'damping'` model (an error is raised otherwise), and the tapering (:literal:`taper`) enforces it. With :literal:`info>=3`, the energy lost in each slice is printed, with a warning when more than 2 (resp. 5) photons are emitted in a slice, i.e. when a finer slicing is recommended.

The module :literal:`MAD.synrad` provides the actions installed by :var:`track` at the slices, :literal:`srad_damp` (single pass), :literal:`srad_dampp` (double pass, :literal:`'+'`) and :literal:`srad_save`, called as :literal:`act(elm, mflw, lw, islc)`. An invalid value of :literal:`radiate` triggers an error.

The radiated one-turn map is not symplectic: :var:`twiss` prints its symplectic deviation, and the damping per mode gives the equilibrium emittances from the quantum excitation accumulated along the ring, see :doc:`Emittances <mad_cmd_emit>`.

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
