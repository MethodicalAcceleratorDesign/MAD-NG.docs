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

The excitation and the damping are integrated along the bodies, see :ref:`Integration of the excitation <sec.emit.adv>`.

The equilibrium emittance :literal:`ex` was compared with the emittance of Sands :math:`C_q\gamma^2 I_5/(J_x I_2)`, computed with the integrals :literal:`synch_2`, :literal:`synch_5` and :literal:`jx` of the same table (:literal:`radint=true`), for a ring of 20 FODO cells with 40 sector bends of 2 m and :math:`\pi/20` each (quadrupoles of 0.5 m with :math:`k_1=\pm 0.6`, drifts of 1 m, ring of 180 m), positrons of 3 GeV and one RF cavity of 3 MV with :literal:`harmon=1` and :literal:`lag=0.5`. In the number of slices per bend, :literal:`ex` converges at the order 4 with the end correction of the damping (default), already close to its limit with one slice, and at the order 2 with the trapezoidal damping (:expr:`option.noradcor=true`).

Both damping integrations converge to the same limit, slightly different from the emittance of Sands. The formulas of Sands are the limit of a vanishing synchrotron tune, without synchro-betatron coupling, which the 6D optics of :var:`twiss` includes. On the same kind of ring with 10 cells, i.e. 20 bends of 2 m and :math:`\pi/10` on 90 m (positrons of 1 GeV, 0.1 MV, 16 slices, the harmonic varied from 200 to 1), the deviation grows with :math:`q_3`, but not as :math:`q_3^2` alone, i.e. a part of the deviation does not depend on :math:`q_3`, and the deviation depends on the ring (it was not compared with an independent 6D computation). A finer slicing of the strongly curved bends is still useful. The integrals of :literal:`radint` are computed analytically in the bends and do not depend on the slicing.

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

The bends of this ring are strongly curved (:math:`\pi/4` over 4 m), hence the default single slice gives :literal:`ex` above the emittance of Sands :math:`C_q\gamma^2 I_5/(J_x I_2)`, with :literal:`synch_2` and :literal:`synch_5` of the same table, and a larger :literal:`nslice` brings it closer (order 4, the remaining error being the damping), while :expr:`MAD.option.noradcor=true` converges more slowly (order 2, the damping by trapezoids). In the same way, :literal:`sigpt` reaches the energy spread of Sands :math:`\sqrt{C_q\gamma^2 I_3/(J_\epsilon I_2)}`. For every slicing, :literal:`sigx` equals :math:`\sqrt{\epsilon_x\beta_{11} + (D_x\,\sigma_{p_t})^2}`, :literal:`et` equals :literal:`sigt` :math:`\times` :literal:`sigpt` at the start up to a small correlation, and :literal:`ey` vanishes to rounding without coupling.

.. _sec.emit.adv:

Advanced: integration of the excitation
---------------------------------------

The excitation of each radiation kick is integrated over its half slice with the linear model of the body, which includes the reference curvature :math:`h`, its focusing :math:`h^2` and the normal gradient :math:`k_1`. With :math:`\ell=l/2` the length of the half slice, :math:`G_s` the generator of the body (of sign given by the side of the kick) and :math:`d` the change of the coordinates for a unit change of :math:`p_t` (including the slopes of the orbit), the covariance per unit of variance density is

.. math::

   W = \int_0^\ell y(u)\,y(u)^T\,du, \qquad y(u)=e^{G_s u}\,d.

The excitation of a mode is one half of the trace of its block of :math:`A_1^{-1} W A_1^{-T}` times the variance density of the energy of the photons, with :math:`A_1` the linear part of the normalizing map at the kick. The integral is computed:

- for :math:`(h^2+|k_1|)\,l^2 < 1.2\cdot10^{-5}`, by the Euler-Maclaurin formula up to the term :math:`l^4/720\,[F''']`, exact for the quartic of a body without focusing;
- otherwise by a polynomial of degree 7 for the exponential and the Gauss-Legendre quadrature with 8 points, exact for this polynomial;
- by the matrix exponential of Van Loan when the bound of the truncation of the polynomial is exceeded, or when the modes cannot be solved at full rank.

The damping is integrated with its end correction at the order 4 in the slices, and by the trapezoidal rule of order 2 with :expr:`MAD.option.noradcor=true`, see :ref:`Integration of the damping <sec.radia.cor>`.
