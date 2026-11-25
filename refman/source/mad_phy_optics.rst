.. _ch.phy.optic:

Optics
======

The optical functions computed by the :doc:`twiss <mad_cmd_twiss>` command are derived from the linear part :math:`A` (a :math:`6\times 6` matrix) of the normalizing map of the one-turn map, i.e. :math:`R = A\,N\,A^{-1}` with :math:`R` the one-turn map and :math:`N` its normal form made of rotations (and damping) in the planes of the modes, see the chapter :doc:`Generic Physics <mad_mod_gphys>`. The normalizing map is tracked along the sequence, and the optical functions are computed from it at each saved position. The same definitions apply to the :doc:`beta0 blocks <mad_gen_beta0>`, which store them, e.g. as initial conditions of transfer lines.

Coordinates
-----------

The coordinates are :math:`(x, p_x, y, p_y, t, p_t)` in the local reference system: :math:`x` and :math:`y` [m] are the transverse positions, :math:`p_x` and :math:`p_y` [1] the transverse momenta normalized by the reference momentum :math:`P_0`, :math:`t` [m] the path length difference with the opposite sign of the time of flight, i.e. :math:`t = s/\beta_0 - c\,T` (or :math:`-c\,T` with :literal:`totalpath=true`), and :math:`p_t = \Delta E/(P_0 c)` [1] the energy deviation normalized by the reference momentum. The relative momentum deviation is :math:`\delta = \sqrt{1 + 2p_t/\beta_0 + p_t^2} - 1`.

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

The dispersions :literal:`dx`, :literal:`dpx`, :literal:`dy` and :literal:`dpy` are the derivatives of the closed orbit with respect to :math:`p_t` (:math:`\delta` with :literal:`dpder`), computed from the columns of :math:`A` attached to the longitudinal plane: :math:`D_i = A_{i,6}` in 4D, and :math:`D_i = (A_{i,6}A_{5,5} - A_{i,5}A_{5,6})/(A_{6,6}A_{5,5} - A_{6,5}A_{5,6})` in 6D. With :literal:`chrom=true`, the columns :literal:`Dx`, :literal:`Dpx`, :literal:`Dy` and :literal:`Dpy` give the same quantities computed by finite difference of the orbits, and the columns :literal:`ddx`, ... the second order dispersions, see :doc:`Twiss <mad_cmd_twiss>`.

Chromatic functions
-------------------

With :literal:`chrom=true`, the chromatic functions are computed by finite difference between the optics of two values of :math:`p_t`: the derivatives of the phase advances :literal:`dmu1`, :literal:`dmu2`, :literal:`dmu3` [:math:`2\pi`], the chromatic amplitude functions (Montague) :math:`W = \sqrt{a^2+b^2}` with :math:`b = (\partial\beta/\partial p_t)/\beta` and :math:`a = \partial\alpha/\partial p_t - \alpha\,b` (columns :literal:`wx` and :literal:`wy`), and their phases :math:`\text{atan2}(a,b)` in units of :math:`2\pi` (columns :literal:`wxp` and :literal:`wyp`). The chromaticities :literal:`dq1`, :literal:`dq2` and :literal:`dq3` of the header are the derivatives of the tunes with respect to :math:`p_t`, from the normal form of the one-turn map by default, or from these finite differences with :literal:`chrom=true`, see the attribute :literal:`chrom` of :doc:`Twiss <mad_cmd_twiss>`. Since :math:`dp_t = \beta_0\,d\delta` on momentum, the derivatives with respect to :math:`\delta` are :math:`\beta_0` times those with respect to :math:`p_t`, e.g. for protons at :math:`\beta_0=0.5` on the ring of the example of :doc:`Twiss <mad_cmd_twiss>`, :literal:`dq1` is :math:`-3.2564` per :math:`p_t` and :math:`-1.6282` per :math:`\delta` (as for :math:`\beta_0 \to 1`), and :literal:`dx` is :math:`6.9246` per :math:`p_t` and :math:`3.4623` per :math:`\delta`. The attribute :literal:`dpder` of :var:`twiss` gives the derivatives with respect to :math:`\delta`, while :literal:`alfap` and :literal:`etap` are always per :math:`\delta`.

Coupling
--------

With :literal:`coupling=true`, the Mais-Ripken functions of all the modes in all the planes are computed, and the Edwards-Teng parametrization of the transverse coupling is added: the functions :literal:`betx` :math:`= \beta_{11}(1+\delta)/\kappa`, :literal:`bety` :math:`= \beta_{22}(1+\delta)/\kappa`, :literal:`alfx` :math:`= \alpha_{11}/\kappa` and :literal:`alfy` :math:`= \alpha_{22}/\kappa` with :math:`\delta` the relative momentum deviation of the orbit, the parameter :literal:`kpa` :math:`\kappa = 1 - \det C`, the coupling matrix :literal:`r11`, :literal:`r12`, :literal:`r21`, :literal:`r22` (:math:`R = -A_{21}A_{11}^{-1}` for the :math:`2\times 2` blocks of the transverse part of :math:`A`), the phases of the eigenvectors :literal:`ev1` and :literal:`ev2`, and the linear coupling resonance driving terms :literal:`f1001` (difference resonance) and :literal:`f1010` (sum resonance). When the coupling is so strong that the modes exchange their planes (:math:`\kappa < 0.1`), the phase advances and the coupled functions follow the modes, see the *mode flip* in :doc:`Twiss <mad_cmd_twiss>`.

Synchrotron radiation integrals
-------------------------------

With :literal:`radint=true`, the synchrotron radiation integrals :math:`I_1` to :math:`I_6` and :math:`I_8` (header :literal:`synch_1` to :literal:`synch_6` and :literal:`synch_8`) are computed from the optics in the bending elements, and give the damping partition numbers :math:`J_x = 1 - I_4/I_2` and :math:`J_\epsilon = 2 + I_4/I_2` (header :literal:`jx` and :literal:`je`). The momentum compaction factor :literal:`alfap`, the phase slip factor :literal:`etap` and the gamma of transition :literal:`gammatr` are computed from the path length of the one-turn map, see :doc:`Twiss <mad_cmd_twiss>`.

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

