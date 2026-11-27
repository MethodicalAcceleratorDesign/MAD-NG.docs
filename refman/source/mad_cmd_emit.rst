Emittances
==========
.. _ch.cmd.emit:

There is no dedicated command to compute the equilibrium emittances: the :var:`twiss` command with :literal:`radiate=true` tracks the damaps with the damping radiation and accumulates the quantum excitation of the modes along the ring, see :doc:`Twiss <mad_cmd_twiss>`.

Equilibrium emittances
----------------------

With :literal:`radiate=true`, the header attributes :literal:`ex`, :literal:`ey` and :literal:`et` of the *mtable* returned by :var:`twiss` are the equilibrium emittances of the modes 1, 2 and 3, i.e.

.. math::

   \epsilon_k = \lambda_k^2\langle\Delta J_k\rangle / (1-\lambda_k^2)

[m] with :math:`\lambda_k^2` the squared moduli of the eigenvalues of the mode :math:`k` of the radiating one-turn map (the damping per turn) and :math:`\langle\Delta J_k\rangle` the excitation of the invariant of the mode accumulated over one turn by the variance of the photons energy at each radiation kick of the tracking. They are :const:`0` for an undamped mode. Any value of :literal:`radiate` considered as true selects the :literal:`'damping'` radiation of the damaps, the quantum excitation being computed separately. The RF cavities must be present (6D) for the longitudinal emittance :literal:`et`. The radiating one-turn map is not symplectic and its symplectic deviation is printed when its normal form is computed.

The excitation is integrated over each slice by the trapezoidal rule with the end correction of Euler-Maclaurin, computed from the derivative of the equations of motion. The corrections of the inner ends of the slices cancel, hence the integral of :math:`\mathcal{H}|h|^3` along the bends converges at the order 4 in the slices. The remaining error comes from the damping of the map (the partition between the modes), of order 2. E.g. for a ring of 20 FODO cells with 40 sector bends of 2 m and :math:`\pi/20` each, positrons of 3 GeV and one RF cavity, :literal:`ex` exceeds the emittance of Sands :math:`C_q\gamma^2 I_5/(J_x I_2)` by 0.11%, 0.045%, 0.012% and 0.0025% for 1 (default), 2, 4 and 8 slices. The trapezoidal rule alone gave 5.5%, 1.4%, 0.35% and 0.086%. The limit for many slices is :math:`-7\cdot 10^{-6}`, i.e. the physics agrees with Sands, and the deviation does not depend on the RF voltage or harmonic (:math:`q_3` from 0.0015 to 0.048). A finer slicing of the strongly curved bends is still useful. The integrals of :literal:`radint` are computed analytically in the bends and do not depend on the slicing.

The attribute :literal:`radint=true` adds the synchrotron radiation integrals :literal:`synch_1` to :literal:`synch_6` and :literal:`synch_8`, and the damping partition numbers :math:`J_x = 1 - I_4/I_2` and :math:`J_\epsilon = 2 + I_4/I_2` (header attributes :literal:`jx` and :literal:`je`) computed from the optics of the reference orbit.

Beam sizes
----------

The attribute :literal:`beamsize=true` adds the columns of the rms beam sizes :literal:`sigx`, :literal:`sigpx`, :literal:`sigy`, :literal:`sigpy`, :literal:`sigt` and :literal:`sigpt` computed from the emittances of the header (the equilibrium emittances with :literal:`radiate`, else those of the beam) and the quantum excitation accumulated since the start (with :literal:`radiate`).

Tapering
--------

The strengths of the elements can be scaled to compensate the energy sawtooth due to the radiation losses before computing the emittances, see the :doc:`Taper <mad_cmd_taper>` command.

Examples
--------

The following example computes the equilibrium emittances, the damping partition numbers and the beam sizes of a small electron ring with an RF cavity. It also prints the symplectic deviation of the radiating one-turn map (information):

.. code-block:: lua

    local sequence, beam, twiss in MAD
    local quadrupole, sbend, rfcavity in MAD.element
    local printf in MAD.utility
    local pi in math
    local els = {}
    for c=0,3 do
      els[#els+1] = quadrupole('qf'..c) { at=10*c  , l=1, k1= 0.3 }
      els[#els+1] = sbend     ('ba'..c) { at=10*c+1, l=4, angle=pi/4 }
      els[#els+1] = quadrupole('qd'..c) { at=10*c+5, l=1, k1=-0.3 }
      els[#els+1] = sbend     ('bb'..c) { at=10*c+6, l=4, angle=pi/4 }
    end
    els[#els+1] = rfcavity 'rf' { at=40, volt=0.1, harmon=1, lag=0.4 }
    local seq = sequence 'ring' { l=40, refer='entry', table.unpack(els) }
    seq.beam = beam { particle='positron', energy=1 }
    local tws = twiss { sequence=seq, radiate=true, radint=true, beamsize=true }
    printf("%.6e %.6e\n", tws.ex, tws.et)          -- 2.287607e-06 1.219167e-04
    printf("%.6f %.6f %.6f\n", tws.q1, tws.q2, tws.q3) -- 1.746696 0.983557 0.002720
    printf("%.6f %.6f\n", tws.jx, tws.je)          -- 0.409776 2.590224
    printf("%.6e %.6e\n", tws.sigx[1], tws.sigt[1]) -- 7.659001e-03 3.670417e-01

The bends of this ring are strongly curved (:math:`\pi/4` over 4 m), hence the default single slice gives :literal:`ex` 3.4% above the emittance of Sands :math:`C_q\gamma^2 I_5/(J_x I_2)`, with :literal:`synch_2` and :literal:`synch_5` of the same table, and :literal:`nslice` = 2, 4, 8, 16 and 32 give 1.2%, 0.32%, 0.082%, 0.022% and 0.0069% (order 2). For the same slicings, :literal:`sigpt` reaches the energy spread of Sands :math:`\sqrt{C_q\gamma^2 I_3/(J_\epsilon I_2)}` to :math:`-0.41\%` (1 slice), :math:`-3.8\cdot 10^{-5}` (8 slices) and :math:`2\cdot 10^{-5}` (16 and 32 slices). For every slicing, :literal:`sigx` equals :math:`\sqrt{\epsilon_x\beta_{11} + (D_x\,\sigma_{p_t})^2}` to :math:`1.6\cdot 10^{-6}`, :literal:`et` equals :literal:`sigt` :math:`\times` :literal:`sigpt` to :math:`5\cdot 10^{-5}` at the start (small correlation), and :literal:`ey` is :math:`10^{-35}` without coupling.
