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

The excitation of each radiation kick is computed over its half slice with the linear body model used for excitation, including the reference curvature :math:`h`, its focusing term :math:`h^2` and the normal gradient :math:`k_1`. Let :math:`\ell=l/2` be the half-slice length, :math:`G_s` the body generator with the sign appropriate to the side of the kick, and :math:`d` the recoil vector for a unit change in :math:`p_t`. The transverse components of :math:`d` account for the slopes of the orbit. With :math:`y(u)=e^{G_s u}d`, the covariance per unit variance density is

.. math::

   W = \int_0^\ell y(u)\,y(u)^T\,du.

The mode excitation is one half of the trace of the corresponding two-coordinate block of :math:`A_1^{-1} W A_1^{-T}`, multiplied by the variance density. Here :math:`A_1` is the linear part of the normalization map at the kick. For :math:`(h^2+|k_1|)l^2 < 1.2\cdot10^{-5}`, the native implementation uses the quartic Euler–Maclaurin formula for weak focusing, through the term :math:`l^4/720\,[F''']`. This formula integrates the quartic drift-like model exactly and neglects higher-order focusing terms. Otherwise the native implementation evaluates the exponential acting on the recoil vector with a polynomial of degree seven and integrates its squared modal components with eight-point Gauss–Legendre quadrature. The quadrature is exact for the squared polynomial. The solver uses Van Loan when the Taylor tail bound is exceeded or the modal solve has incomplete rank. In the Van Loan method, writing :math:`E=\exp(\ell\left[\begin{smallmatrix}-G_s&dd^T\\0&G_s^T\end{smallmatrix}\right])`, the covariance is :math:`W=E_{22}^T E_{12}`.

The damping end correction is applied in the elements with a dipole or solenoid field on the orbit when its significance criterion is met. It is applied at body ends and at interfaces between unequal slices. The corrected quadrature has fourth-order slicing error at first order in the radiation. The trapezoidal rule remains second order with :literal:`noradcor=true`. See :doc:`Radiation <mad_phy_radiation>`.

The equilibrium emittance :literal:`ex` is compared below with the emittance of Sands :math:`C_q\gamma^2 I_5/(J_x I_2)`, computed with the integrals :literal:`synch_2`, :literal:`synch_5` and :literal:`jx` of the same table (:literal:`radint=true`), for a ring of 20 FODO cells with 40 sector bends of 2 m and :math:`\pi/20` each (quadrupoles of 0.5 m with :math:`k_1=\pm 0.6`, drifts of 1 m, ring of 180 m), positrons of 3 GeV and one RF cavity of 3 MV with :literal:`harmon=1` and :literal:`lag=0.5` (:math:`q_3=0.0028`):

.. list-table::
   :header-rows: 1
   :widths: 30 20 25 25

   * - Damping
     - Slices per bend
     - :literal:`ex` / Sands :math:`- 1`
     - Convergence
   * - with the end correction (default)
     - 1 (default)
     - :const:`-6.6e-6`
     - order 4
   * -
     - 2
     - :const:`-6.5e-6`
     -
   * -
     - 4
     - :const:`-6.1e-6`
     -
   * -
     - 8
     - :const:`-5.9e-6`
     -
   * -
     - 16
     - :const:`-5.7e-6`
     -
   * - trapezoidal (:literal:`noradcor=true`)
     - 1
     - :const:`2.1e-3`
     - order 2
   * -
     - 2
     - :const:`5.1e-4`
     -
   * -
     - 4
     - :const:`1.2e-4`
     -
   * -
     - 8
     - :const:`2.6e-5`
     -
   * -
     - 16
     - :const:`2.3e-6`
     -

Both damping integrations converge to the same limit, :math:`-5.7\cdot 10^{-6}` from Sands (the trapezoidal values extrapolated at order 2 give it too), and the end correction gives it already with one slice to :math:`10^{-6}`. The formulas of Sands are the limit of a vanishing synchrotron tune, without synchro-betatron coupling, which the 6D optics of :var:`twiss` includes. On a ring of 10 FODO cells with 20 bends of 2 m and :math:`\pi/10` (positrons of 1 GeV, 0.1 MV, 16 slices, the harmonic varied from 200 to 1), the deviation grows roughly as :math:`q_3^2`:

.. list-table::
   :header-rows: 1
   :widths: 25 25 25 25

   * - Harmonic
     - :math:`q_3`
     - :literal:`ex` / Sands :math:`- 1`
     - Ratio to :math:`q_3^2`
   * - 200
     - 0.0269
     - :const:`1.0e-3`
     - 1.4
   * - 50
     - 0.0134
     - :const:`1.7e-4`
     - 0.96
   * - 20
     - 0.0085
     - :const:`6.5e-5`
     - 0.90
   * - 5
     - 0.0043
     - :const:`1.7e-5`
     - 0.97
   * - 1
     - 0.0019
     - :const:`5.6e-6`
     - 1.6

The ratio is not constant (it was not compared with an independent 6D computation), and the coefficient depends on the ring: in the 3 GeV ring above, the deviation is :math:`-5.7\cdot 10^{-6}` for :math:`q_3=0.0028` and :math:`-2.1\cdot 10^{-6}` for :math:`q_3=0.0087` (:literal:`harmon=10`). A finer slicing of the strongly curved bends is still useful. The integrals of :literal:`radint` are computed analytically in the bends and do not depend on the slicing.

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

The bends of this ring are strongly curved (:math:`\pi/4` over 4 m), hence the default single slice gives :literal:`ex` :math:`5.6\cdot 10^{-4}` above the emittance of Sands :math:`C_q\gamma^2 I_5/(J_x I_2)`, with :literal:`synch_2` and :literal:`synch_5` of the same table, and :literal:`nslice` = 2, 4, 8 and 16 give :math:`5.2\cdot 10^{-5}`, :math:`2.1\cdot 10^{-5}`, :math:`1.9\cdot 10^{-5}` and :math:`1.9\cdot 10^{-5}` (order 4, the remaining error being the damping), while :literal:`noradcor=true` gives 5.5%, 1.3%, 0.32%, 0.082% and 0.022% for 1 to 16 slices (order 2, the damping by trapezoids). For the same slicings, :literal:`sigpt` reaches the energy spread of Sands :math:`\sqrt{C_q\gamma^2 I_3/(J_\epsilon I_2)}` to :math:`-1.8\cdot 10^{-5}` (1 slice) and :math:`2.5\cdot 10^{-5}` (2 to 32 slices), and with :literal:`noradcor=true` to :math:`-0.41\%` (1 slice) and :math:`-3.8\cdot 10^{-5}` (8 slices). For every slicing, :literal:`sigx` equals :math:`\sqrt{\epsilon_x\beta_{11} + (D_x\,\sigma_{p_t})^2}` to :math:`4.3\cdot 10^{-6}` (largest over the rows), :literal:`et` equals :literal:`sigt` :math:`\times` :literal:`sigpt` to :math:`5\cdot 10^{-5}` at the start (small correlation), and :literal:`ey` is below :math:`10^{-34}` without coupling.
