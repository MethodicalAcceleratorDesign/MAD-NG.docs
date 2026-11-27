.. _ch.phy.optic:

Optics
======

The optical functions computed by the :doc:`twiss <mad_cmd_twiss>` command are derived from the linear part :math:`A` (a :math:`6\times 6` matrix) of the normalizing map of the one-turn map, i.e. :math:`R = A\,N\,A^{-1}` with :math:`R` the one-turn map and :math:`N` its normal form made of rotations (and damping) in the planes of the modes, see the chapter :doc:`Generic Physics <mad_mod_gphys>`. The normalizing map is tracked along the sequence, and the optical functions are computed from it at each saved position. The same definitions apply to the :doc:`beta0 blocks <mad_gen_beta0>`, which store them, e.g. as initial conditions of transfer lines.

Coordinates
-----------

The coordinates are :math:`(x, p_x, y, p_y, t, p_t)` in the local reference system: :math:`x` and :math:`y` [m] are the transverse positions, :math:`p_x` and :math:`p_y` [1] the transverse momenta normalized by the reference momentum :math:`P_0`, :math:`t` [m] the path length difference with the opposite sign of the time of flight, i.e. :math:`t = s/\beta_0 - c\,T` (or :math:`-c\,T` with :literal:`totalpath=true`), and :math:`p_t = \Delta E/(P_0 c)` [1] the energy deviation normalized by the reference momentum. The relative momentum deviation is

.. math::

   \delta = \sqrt{1 + 2p_t/\beta_0 + p_t^2} - 1.


Mais-Ripken functions
---------------------

The optical functions of the mode :math:`j` (:math:`j=1,2,3`) in the plane :math:`i` (:math:`i=1,2,3` for :math:`x`, :math:`y` and :math:`t`) are computed from the elements of :math:`A`, with :math:`a = 2i-1`, :math:`b = 2j-1`:

.. math::

    \beta_{ij} = \frac{A_{a,b}^2 + A_{a,b+1}^2}{d_j^2}, \quad
    \alpha_{ij} = -\frac{A_{a,b}A_{a+1,b} + A_{a,b+1}A_{a+1,b+1}}{d_j^2}, \quad
    \gamma_{ij} = \frac{A_{a+1,b}^2 + A_{a+1,b+1}^2}{d_j^2},

where :math:`d_j^2 = |(A^T S A)_{2j-1,2j}|` removes the damping of the mode, i.e. :math:`d_j = 1` for a symplectic map. They are the columns :literal:`betaij`, :literal:`alfaij` and :literal:`gamaij` of the :var:`twiss` *mtable* [m, 1, 1/m for the transverse planes], the diagonal functions :literal:`beta11`, :literal:`beta22` and :literal:`beta33` being always computed, and the others with :literal:`coupling=true`. Without coupling, :literal:`beta11`, :literal:`alfa11` and :literal:`gama11` (resp. :literal:`beta22`, ...) are the usual Twiss functions of the plane :math:`x` (resp. :math:`y`), with :math:`\beta\gamma - \alpha^2 = 1`. Without RF cavities (4D), the mode 3 does not exist and its functions are set to the upright unit ellipse, i.e. :math:`\beta_{33}=\gamma_{33}=1`, :math:`\alpha_{33}=0`.

Phase advances and tunes
------------------------

The phase advances :literal:`mu1`, :literal:`mu2` and :literal:`mu3` are the angles of the rotations of the modes accumulated along the sequence, in units of :math:`2\pi`, and continuous (not wrapped). Their values at the end of a ring are the tunes :literal:`q1`, :literal:`q2` and :literal:`q3` of the header, the fractional parts of :literal:`q1` and :literal:`q2` being checked against the eigentunes of the normal form for the one-turn maps (with a warning if they differ), and of :literal:`q3` with :literal:`MAD.option.q3chk`. The phase advance of mode 3 and the tune :literal:`q3` are positive above the transition energy and negative below.

Dispersions
-----------

The dispersions :literal:`dx`, :literal:`dpx`, :literal:`dy` and :literal:`dpy` are the derivatives of the closed orbit with respect to :math:`p_t` (:math:`\delta` with :literal:`dpder`), computed from the columns of :math:`A` attached to the longitudinal plane: :math:`D_i = A_{i,6}` in 4D, and

.. math::

   D_i = (A_{i,6}A_{5,5} - A_{i,5}A_{5,6})/(A_{6,6}A_{5,5} - A_{6,5}A_{5,6})

in 6D. With :literal:`chrom=true`, the columns :literal:`Dx`, :literal:`Dpx`, :literal:`Dy` and :literal:`Dpy` give the same quantities computed by finite difference of the orbits, and the columns :literal:`ddx`, ... the second order dispersions, see :doc:`Twiss <mad_cmd_twiss>`.

Chromatic functions
-------------------

With :literal:`chrom=true`, the chromatic functions are computed by finite difference between the optics of two values of :math:`p_t`: the derivatives of the phase advances :literal:`dmu1`, :literal:`dmu2`, :literal:`dmu3` [:math:`2\pi`], the chromatic amplitude functions (Montague) :math:`W = \sqrt{a^2+b^2}` with :math:`b = (\partial\beta/\partial p_t)/\beta` and :math:`a = \partial\alpha/\partial p_t - \alpha\,b` (columns :literal:`wx` and :literal:`wy`), and their phases :math:`\text{atan2}(a,b)` in units of :math:`2\pi` (columns :literal:`wxp` and :literal:`wyp`). The chromaticities :literal:`dq1`, :literal:`dq2` and :literal:`dq3` of the header are the derivatives of the tunes with respect to :math:`p_t`, from the normal form of the one-turn map by default, or from these finite differences with :literal:`chrom=true`, see the attribute :literal:`chrom` of :doc:`Twiss <mad_cmd_twiss>`. Since :math:`dp_t = \beta_0\,d\delta` on momentum, the derivatives with respect to :math:`\delta` are :math:`\beta_0` times those with respect to :math:`p_t`, e.g. for protons at :math:`\beta_0=0.5` on the ring of the example of :doc:`Twiss <mad_cmd_twiss>`, :literal:`dq1` is :math:`-3.2564` per :math:`p_t` and :math:`-1.6282` per :math:`\delta` (as for :math:`\beta_0 \to 1`), and :literal:`dx` is :math:`6.9246` per :math:`p_t` and :math:`3.4623` per :math:`\delta`. The attribute :literal:`dpder` of :var:`twiss` gives the derivatives with respect to :math:`\delta`, while :literal:`alfap` and :literal:`etap` are always per :math:`\delta`.

Coupling
--------

With :literal:`coupling=true`, the Mais-Ripken functions of all the modes in all the planes are computed, and the Edwards-Teng parametrization of the transverse coupling is added: the functions :literal:`betx` :math:`= \beta_{11}(1+\delta)/\kappa`, :literal:`bety` :math:`= \beta_{22}(1+\delta)/\kappa`, :literal:`alfx` :math:`= \alpha_{11}/\kappa` and :literal:`alfy` :math:`= \alpha_{22}/\kappa` with :math:`\delta` the relative momentum deviation of the orbit, the parameter :literal:`kpa` :math:`\kappa = 1 - \det C`, the coupling matrix :literal:`r11`, :literal:`r12`, :literal:`r21`, :literal:`r22` (:math:`R = -A_{21}A_{11}^{-1}` for the :math:`2\times 2` blocks of the transverse part of :math:`A`), the phases of the eigenvectors :literal:`ev1` and :literal:`ev2`, and the linear coupling resonance driving terms :literal:`f1001` (difference resonance) and :literal:`f1010` (sum resonance). When the coupling is so strong that the modes exchange their planes (:math:`\kappa < 0.1`), the phase advances and the coupled functions follow the modes, see the *mode flip* in :doc:`Twiss <mad_cmd_twiss>`.

Synchrotron radiation integrals
-------------------------------

With :literal:`radint=true`, the synchrotron radiation integrals :math:`I_1` to :math:`I_6` and :math:`I_8` (header :literal:`synch_1` to :literal:`synch_6` and :literal:`synch_8`) are computed from the optics in the bending elements, and give the damping partition numbers :math:`J_x = 1 - I_4/I_2` and :math:`J_\epsilon = 2 + I_4/I_2` (header :literal:`jx` and :literal:`je`). The momentum compaction factor :literal:`alfap`, the phase slip factor :literal:`etap` and the gamma of transition :literal:`gammatr` are computed from the path length of the one-turn map, see :doc:`Twiss <mad_cmd_twiss>`.

.. _sec.optics.verif:

Verification against first principles
-------------------------------------

The optical functions, the dispersions, the chromaticities and the radiation integrals of :var:`twiss` (module :doc:`gphys <mad_mod_gphys>`) are compared with independent computations. These use the analytic transfer matrices of the sector bends, the thick quadrupoles and the drifts (at :math:`\delta` for the chromaticities), and the eigenvectors of the one-turn matrix given by an external linear algebra library (numpy) for the coupling. The lattices are rings of 20 cells for a proton of 2 GeV (:math:`\beta_0 = 0.883`). The FODO cells have quadrupoles of 0.5 m with :math:`k_1=\pm 0.6`, drifts of 1 m and, for the optics with dispersion, sector bends of 2 m and :math:`2\pi/40` each:

- **Twiss functions and tunes:** :math:`\beta_{11}`, :math:`\alpha_{11}`, the dispersions and the fractional tunes agree to :math:`10^{-14}`. The dispersion :literal:`dx` of :var:`twiss` is per :math:`p_t`, hence :math:`D_\delta = \beta_0\,` :literal:`dx`.
- **Conditioning near a half-integer tune:** in this ring the vertical tune is 4.49997, close to a half integer (:math:`\cos\mu_y = -0.99999998`), hence :math:`\beta_{22}` and :math:`\alpha_{22}` agree only to :math:`5\cdot 10^{-11}` and :math:`2\cdot 10^{-11}`. The one-turn matrix agrees to :math:`8\cdot 10^{-14}`, the optical functions :math:`\beta = R_{34}/\sin\mu` amplifying its rounding by :math:`1/\sin\mu`, a property of the optics itself, not of the method.
- **Radiation integrals:** :math:`I_2 = 2\pi h` and :math:`I_3 = 2\pi h^2` (isomagnetic ring), and :math:`I_1`, :math:`I_4` and :math:`I_5` integrated by Simpson's rule on the analytic optics inside the bends, agree to :math:`2.4\cdot 10^{-15}` (relative). :literal:`jx` equals :math:`1 - I_4/I_2` and :literal:`alfap` equals :math:`I_1/C` to :math:`2.4\cdot 10^{-14}`.
- **Chromaticities:** for the FODO cells without bends, the chromaticities of the normal form (per :math:`p_t`) give :math:`dq/d\delta = \beta_0\,dq/dp_t = -2.370908911246`. They give also :math:`d^2q/d\delta^2 = \beta_0^2\,d^2q/dp_t^2 + \beta_0/\gamma_0^2\,dq/dp_t`. These agree with the tunes of the exact linear maps at :math:`\delta` (focusing :math:`k_1/(1+\delta)`, drifts :math:`l/(1+\delta)`) differentiated by Richardson to :math:`2\cdot 10^{-12}` and :math:`7\cdot 10^{-10}`, the accuracy of the finite differences.
- **Coupling:** with a thin skew quadrupole (:literal:`ksl[2]=0.05`) in a cell with :math:`k_1 = 0.6, -0.48`, the Mais-Ripken functions :literal:`beta11`, :literal:`beta12`, :literal:`beta21`, :literal:`beta22` and the corresponding :math:`\alpha` agree with :math:`\beta^j_i = |v_j(i)|^2` and :math:`\alpha^j_i = -\mathrm{Re}(\bar{v}_j(i)\,v_j(p_i))`. These come from the eigenvectors :math:`v_j` normalized by :math:`\bar{v}^T S v = 2i`, and they agree to :math:`8\cdot 10^{-14}`, the eigentunes to :math:`10^{-16}`.
- **Edwards-Teng:** in the same ring with :math:`k_s = 0.02` and :math:`0.05`, the functions :literal:`betx`, :literal:`bety`, :literal:`alfx`, :literal:`alfy`, :literal:`kpa` and the matrix :literal:`r11` ... :literal:`r22` at the start agree with the decoupling of the one-turn matrix of D. Sagan and D. Rubin (PRSTAB 2, 1999), computed independently with numpy, :math:`V^{-1}MV = \text{diag}(A, B)` with :math:`V = \begin{pmatrix}\gamma I & C\\ -\bar C & \gamma I\end{pmatrix}` and :math:`\bar C` the symplectic conjugate of :math:`C`: the Twiss functions of :math:`A` and :math:`B` to :math:`2\cdot 10^{-12}`, :literal:`kpa` :math:`= \gamma^2 = 1-\det C` to 12 digits, and :math:`R = \bar C/\gamma` to :math:`2\cdot 10^{-15}`.
- **Weak to full coupling:** :literal:`kpa` and the matrix :math:`R` are computed from the :math:`2\times 2` blocks of :math:`A` without division by the coupling, and the singularity of the Edwards-Teng parametrization at full exchange (:math:`\kappa\to 0`, :math:`R = \bar C/\gamma\to\infty`) is avoided by the mode flip below :math:`\kappa = 0.1`, hence :math:`|R| \leq 3`. For a pure rotation of the frame by :math:`\theta` (two :var:`srotation` of :math:`\pm\theta` around a drift in a FODO ring), :literal:`kpa` :math:`=\cos^2\theta` and :math:`R = \tan\theta\,I` to all the printed digits for :math:`\theta` from :math:`10^{-6}` to the flip, then :literal:`kpa` :math:`=\sin^2\theta` and :math:`R = -\cot\theta\,I` up to :math:`\pi/2-10^{-4}`, while a coupling with :math:`\beta_{12}/\beta_{11} < 10^{-14}` (:literal:`cplg_tol`) is set to zero.
- **Coupling RDTs:** in the ring of the example below (tunes 1.7399, 0.9839), a thin skew quadrupole of strength :math:`k_s` gives the moduli of the first order

  .. math::

     |f_{1001}| = \frac{|k_s|\sqrt{\beta_x\beta_y}}{8\,|\sin\pi(Q_x-Q_y)|}, \qquad |f_{1010}| = \frac{|k_s|\sqrt{\beta_x\beta_y}}{8\,|\sin\pi(Q_x+Q_y)|},

  with the betas at the skew quadrupole, the same at all the rows, to :math:`8.4\cdot 10^{-7}` and :math:`10^{-6}` for :math:`k_s = 10^{-4}`, the deviation growing as :math:`k_s^2` (second order, :math:`8.6\cdot 10^{-3}` for :math:`k_s = 10^{-2}`). Between two rows not separated by the source, their phases rotate by :math:`-2\pi(\Delta\mu_x - \Delta\mu_y)` and :math:`-2\pi(\Delta\mu_x + \Delta\mu_y)` to all the printed digits.
- **Synchrotron tune:** in a ring of four cells (40 m, :math:`\alpha_p = 0.4722`) with one thin RF cavity, the tune :literal:`q3` of :var:`twiss` (without radiation) agrees with the thin cavity formula

  .. math::

     \cos 2\pi Q_s = 1 - 2(\pi Q_{s0})^2,



  .. math::

     Q_{s0}^2 = |\eta|\,h\,qV/(2\pi\beta^2E)

  with the slip factor :math:`\eta = \alpha_p - 1/\gamma^2` of the 4D :var:`twiss`, to :math:`2.6\cdot 10^{-6}` for :math:`Q_s=0.0027` (positrons of 1 GeV, :math:`V=0.1` MV, :literal:`harmon=1`), :math:`2.6\cdot 10^{-8}` for :math:`Q_s=0.00027` (protons of 100 GeV) and :math:`9\cdot 10^{-4}` for :math:`Q_s=0.047` (protons of 1 GeV, 1 MV, :literal:`harmon=4`), i.e. the deviation grows as :math:`Q_s^2` (smooth formula :math:`Q_{s0}`: :math:`10^{-5}` for :math:`Q_s=0.0027`). The sign of :literal:`q3` follows the transition, positive above (:math:`\eta>0`, stable phase :math:`\pi`, :literal:`lag=0.5`) and negative below (:math:`\eta<0`, :literal:`lag=0`), as in PTC. With :literal:`lag=0` above the transition, :var:`cofind` converges to the nearest fixed point, which is unstable, and :var:`twiss` restarts in 4D with a warning.

Examples
--------

The following example computes the optics of a small ring coupled by a skew quadrupole: the Mais-Ripken function :literal:`beta12` and the coupling RDTs :literal:`f1001` and :literal:`f1010` are non-zero, while the Twiss functions, the dispersion and the momentum compaction keep their meaning:

.. code-block:: mad

    local sequence, beam, twiss in MAD
    local quadrupole, sbend, multipole in MAD.element
    local printf in MAD.utility
    local pi in math
    local els = {}
    for c=0,3 do
      els[#els+1] = quadrupole('qf'..c) { at=10*c  , l=1, k1= 0.3 }
      els[#els+1] = sbend     ('ba'..c) { at=10*c+1, l=4, angle=pi/4 }
      els[#els+1] = quadrupole('qd'..c) { at=10*c+5, l=1, k1=-0.3 }
      els[#els+1] = sbend     ('bb'..c) { at=10*c+6, l=3.8, angle=pi/4 }
    end
    els[#els+1] = multipole 'sq' { at=39.9, ksl={0, 0.01} }  -- skew quadrupole
    local seq = sequence 'ring' { l=40, refer='entry', els }
    seq.beam = beam { particle='positron', energy=1 }
    local tw = twiss { sequence=seq, coupling=true }
    local i = tw:index_of('qf0')
    printf("q1=%.6f q2=%.6f\n", tw.q1, tw.q2)      -- q1=1.739898 q2=0.983866
    printf("beta11=%.4f beta22=%.4f beta12=%.4e dx=%.4f\n",
            tw.beta11[i], tw.beta22[i], tw.beta12[i], tw.dx[i])
                                -- beta11=23.6584 beta22=3.4567 beta12=3.9598e-02 dx=4.2115
    printf("|f1001|=%.4e |f1010|=%.4e\n", tw.f1001[i]:cabs(), tw.f1010[i]:cabs())
                                -- |f1001|=1.6428e-02 |f1010|=1.4934e-02
    printf("alfap=%.6f gammatr=%.4f\n", tw.alfap, tw.gammatr) -- alfap=0.460577 gammatr=1.4735

