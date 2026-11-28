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

The excitation of each radiation kick is integrated exactly over its half slice with the linear map of the body (curvature :math:`h`, focusing :math:`h^2` and gradient :math:`k_1`) by the method of Van Loan: :math:`W = \int y\,y^T du` with :math:`y = e^{Gu} d` is a block of :math:`\exp\left(\begin{smallmatrix}-G & d\,d^T\\ 0 & G^T\end{smallmatrix}\right) l/2`, and the excitation of each mode is :math:`\text{tr}(A_1^{-1} W A_1^{-T})`, exact for a constant field of the body. When the focusing over the slice is negligible, :math:`(h^2+|k_1|)\,l^2 < 1.2\cdot 10^{-5}`, the end correction of Euler-Maclaurin up to the term :math:`l^4/720\,[F''']` is used instead, exact for the quartic integrand of a drift-like body (:math:`\beta` quadratic, :math:`D''=h`) up to :math:`O(\phi^2)`, at a lower cost. The damping of the map gets its end correction of Euler-Maclaurin in the elements with a dipole or solenoid field on the orbit (see :doc:`Radiation <mad_phy_radiation>`), which makes the emittances converge at the order 4; the option :literal:`noradcor=true` leaves it to the trapezoidal rule (order 2). E.g. for a ring of 20 FODO cells with 40 sector bends of 2 m and :math:`\pi/20` each (quadrupoles of 0.5 m with :math:`k_1=\pm 0.6`, drifts of 1 m), positrons of 3 GeV and one RF cavity of 3 MV, :literal:`ex` differs from the emittance of Sands :math:`C_q\gamma^2 I_5/(J_x I_2)` by :math:`6.7\cdot 10^{-7}`, :math:`6.5\cdot 10^{-7}`, :math:`1.1\cdot 10^{-6}` and :math:`1.3\cdot 10^{-6}` for 1 (default), 2, 4 and 8 slices, and with :literal:`noradcor=true` by :math:`2.1\cdot 10^{-3}`, :math:`5.2\cdot 10^{-4}`, :math:`1.3\cdot 10^{-4}` and :math:`3.3\cdot 10^{-5}` (order 2), the limit for many slices being :math:`1.5\cdot 10^{-6}`, i.e. the physics agrees with Sands. The formulas of Sands are the limit of a vanishing synchrotron tune, without synchro-betatron coupling, which the 6D optics of :var:`twiss` includes: the deviation grows as :math:`q_3^2`, e.g. :math:`1.0\cdot 10^{-3}`, :math:`1.7\cdot 10^{-4}`, :math:`6.5\cdot 10^{-5}` and :math:`1.9\cdot 10^{-5}` for :math:`q_3` = 0.027, 0.013, 0.0085 and 0.0044 (ring of 10 FODO cells with 20 bends of 2 m and :math:`\pi/10`, positrons of 1 GeV, 8 slices, the RF voltage and harmonic varied), i.e. about :math:`q_3^2` (coefficient 0.9 to 1.4, not compared with an independent 6D computation). The coefficient depends on the ring, e.g. FCC-ee at the Z energy gives :math:`8.4\cdot 10^{-5}` for :math:`q_3=0.0247` (Sands from the integrals of the radiating :var:`twiss` with :literal:`radint=true`, i.e. on the orbit with the energy sawtooth and with its :literal:`jx`). For FCC-ee at the Z energy (lattice of the example :literal:`ex-fcc_ee`, 3014 bends up to 119 m, weakly bent), :literal:`ex` with one slice is :math:`5.5\cdot 10^{-7}` below its limit :math:`2.7103771\cdot 10^{-10}` (:math:`7.2\cdot 10^{-7}` with :literal:`noradcor=true`, the time being the same within 2%, the dipoles of 2.08 mrad not being corrected), and :math:`3\cdot 10^{-9}` below with 8 slices in the bends (limit extrapolated from 4 and 8 slices everywhere). A finer slicing of the strongly curved bends is still useful. The integrals of :literal:`radint` are computed analytically in the bends and do not depend on the slicing.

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
    printf("%.6e %.6e\n", tws.ex, tws.et)          -- 2.214469e-06 1.229081e-04
    printf("%.6f %.6f %.6f\n", tws.q1, tws.q2, tws.q3) -- 1.746696 0.983557 0.002720
    printf("%.6f %.6f\n", tws.jx, tws.je)          -- 0.409776 2.590224
    printf("%.6e %.6e\n", tws.sigx[1], tws.sigt[1]) -- 7.540528e-03 3.685308e-01

The bends of this ring are strongly curved (:math:`\pi/4` over 4 m), hence the default single slice gives :literal:`ex` :math:`5.6\cdot 10^{-4}` above the emittance of Sands :math:`C_q\gamma^2 I_5/(J_x I_2)`, with :literal:`synch_2` and :literal:`synch_5` of the same table, and :literal:`nslice` = 2, 4, 8 and 16 give :math:`5.2\cdot 10^{-5}`, :math:`2.1\cdot 10^{-5}`, :math:`1.9\cdot 10^{-5}` and :math:`1.9\cdot 10^{-5}` (order 4, the remaining error being the damping), while :literal:`noradcor=true` gives 5.5%, 1.3%, 0.32%, 0.082% and 0.022% for 1 to 16 slices (order 2, the damping by trapezoids). For the same slicings, :literal:`sigpt` reaches the energy spread of Sands :math:`\sqrt{C_q\gamma^2 I_3/(J_\epsilon I_2)}` to :math:`-1.8\cdot 10^{-5}` (1 slice) and :math:`2.5\cdot 10^{-5}` (2 to 32 slices), and with :literal:`noradcor=true` to :math:`-0.41\%` (1 slice) and :math:`-3.8\cdot 10^{-5}` (8 slices). For every slicing, :literal:`sigx` equals :math:`\sqrt{\epsilon_x\beta_{11} + (D_x\,\sigma_{p_t})^2}` to :math:`1.6\cdot 10^{-6}`, :literal:`et` equals :literal:`sigt` :math:`\times` :literal:`sigpt` to :math:`5\cdot 10^{-5}` at the start (small correlation), and :literal:`ey` is below :math:`10^{-34}` without coupling.
