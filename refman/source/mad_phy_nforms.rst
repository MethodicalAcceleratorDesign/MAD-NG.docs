.. _ch.phy.nform:

Normal Forms
============

The normal form of a one-turn map :math:`\mathcal{M}` (a damap, possibly with parameters) is computed by the function :func:`normal` of the :doc:`Generic Physics <mad_mod_gphys>` module with the method of E. Forest (PTC/FPP):

.. math::

   \mathcal{M} = \mathcal{A}\,\mathcal{N}\,\mathcal{A}^{-1},

where :math:`\mathcal{A}` is the normalizing map and :math:`\mathcal{N}` the normal form, i.e. an amplitude dependent rotation in each mode (with damping for a radiating map). The :doc:`twiss <mad_cmd_twiss>` command uses it to compute the tunes, the chromaticities, the normalizing map tracked along the lattice (optical functions, attribute :literal:`trkopt`) and the resonance driving terms (attribute :literal:`trkrdt`). The methods and the fields of the normal form are described in :doc:`Generic Physics <mad_mod_gphys>`.

Normalization
-------------

The normalizing map is built in three steps

.. math::

   \mathcal{A} = \mathcal{A}_0\,\mathcal{A}_1\,\mathcal{A}_2


**closed form** :math:`\mathcal{A}_0`
	The translation to the fixed point of the map, including the dispersion (dependence on :math:`p_t`) for the maps that do not change :math:`p_t` (4D, 5D).

**linear normal form** :math:`\mathcal{A}_1`
	The linear map to the Courant-Snyder basis built from the eigenvectors of the linear part, after its stabilization and symplectification (Cayley transform) controlled by the tolerances of the section Tolerances of :doc:`Generic Physics <mad_mod_gphys>`, which gives the eigentunes of the modes (assigned to the planes by their eigenvectors), the Mais-Ripken optical functions and the dispersions, see :doc:`Optics <mad_phy_optics>`.

**nonlinear normal form** :math:`\mathcal{A}_2`
	The map, expressed in the basis of the complex phasors of the modes, that removes order by order the non-resonant terms of the map, i.e. the terms of the vector field with the denominator :math:`1 - \lambda^{m}` (:math:`\lambda` the eigenvalues), while the resonant terms (the kernel, same exponents for the two phasors of each mode) remain in :math:`\mathcal{N}` and give the amplitude detuning. The resonances given in the second argument of :func:`normal` are also kept in :math:`\mathcal{N}` (normal form near a resonance), and a warning is emitted when a small denominator is met.

The computation can stop after the closed form or after the linear normal form, e.g. for the maps of order 1. The map is a damap of at least 6 variables, 6D (rank 6) or without change of :math:`p_t` (rank 4, i.e. 4D or 5D, :math:`t` and :math:`p_t` processed as parameters, coasting), with parameters (knobs) of any order.

Tunes and Detuning
------------------

The tunes of the modes are the phases of the rotations of :math:`\mathcal{N}` in units of :math:`2\pi`. Their dependence on the actions :math:`J_x`, :math:`J_y`, :math:`J_t` (amplitude detuning, PTC convention) and on :math:`p_t` are given as derivatives (the Taylor coefficients of the kernel times the factorials of the exponents), and their dependence on the parameters as Taylor coefficients. The chromaticities are the derivatives :math:`\partial^o q/\partial p_t^o` for the maps of rank 4 (4D, 5D). In 6D, :math:`p_t` oscillates and the tunes depend on :math:`J_t` instead: the chromaticities of the normal form are :const:`0`, and :var:`twiss` gives the 6D chromaticities with :literal:`chrom="56D"` or :literal:`"6D"`. The tune of mode 3 is positive above the transition energy and negative below, as in PTC.

The actions follow the convention of PTC,

.. math::

   J = \gamma x^2 + 2\alpha x p_x + \beta p_x^2,

i.e. :math:`x = \sqrt{J\beta}\cos\phi`, which is twice the Courant-Snyder action. For example, a thin octupole of integrated strength :literal:`knl[4]` :math:`=k_3l` at the betas :math:`\beta_x, \beta_y` adds :math:`\partial q_1/\partial J_x = k_3l\,\beta_x^2/(32\pi)`, :math:`\partial q_1/\partial J_y = -k_3l\,\beta_x\beta_y/(16\pi)` and :math:`\partial q_2/\partial J_y = k_3l\,\beta_y^2/(32\pi)`, found to 12 digits in a FODO cell. The maps are those of the exact Hamiltonian, hence a lattice without nonlinear magnet has a small kinematic detuning (:math:`0.045` for :math:`\partial q_1/\partial J_x` in this cell), which adds to these formulas.

.. _sec.nform.orders:

Orders of the Map
-----------------

The normal form gives the exact Taylor coefficients of the tunes and of the RDTs of the map: a coefficient depends only on the terms of the map up to a given order, and keeps all its digits for any higher order of the map, e.g. the tune, the chromaticities and the detunings of a ring with sextupoles are bit-identical for the orders 3 to 7 of the map. A coefficient needing a higher order than the orders of the map, i.e. whose monomial is not representable in the GTPSA descriptor of the map (total order, orders per variable or of the knobs), is returned as :const:`0` with the warning :literal:`normal form: term <monomial> is beyond the orders of the map, 0 returned`. A term within the orders but absent from the normal form, e.g. :literal:`gnfu'110000'` of the kernel or a knob that changes nothing, is :const:`0` without warning. The orders needed are:

======================================================================================  =================================================================================================
Quantity                                                                                Order of the map
======================================================================================  =================================================================================================
tunes :math:`q_1, q_2, q_3`                                                             :math:`1`
chromaticity of order :math:`o` (4D, 5D)                                                :math:`o+1`, with :literal:`pt` :math:`\geq o`
detuning of orders :math:`i, j` in :math:`J_x, J_y`, :math:`k` in :math:`J_t` (6D)      :math:`2(i+j+k)+1`
detuning of orders :math:`i, j` in :math:`J_x, J_y`, :math:`k` in :math:`p_t` (4D, 5D)  :math:`2(i+j)+k+1`, with :literal:`pt` :math:`\geq k`
RDT :math:`f_{jklm}`, :math:`h_{jklm}` (:math:`f_{jklmnp}` in 6D)                       :math:`j+k+l+m` (:math:`+n+p`), the degree of the term
term of order :math:`p` in the knobs                                                    :literal:`po` :math:`\geq p`, total order :literal:`to` :math:`\geq` the order above :math:`+\,p`
======================================================================================  =================================================================================================

For example, a map of order 3 gives the chromaticities of order 2, the first order detuning and the RDTs of degree 3 (sextupoles), and a map of order 4 the RDTs of degree 4 (octupoles) and the chromatic detuning :math:`\partial^2 q_1/\partial J_x\partial p_t`. The RDTs of degree :math:`n` are determined by the map of order :math:`n-1`, but the generating function is stored with the order of the map, hence the order :math:`n`. The default total order :expr:`to=mo+po` of a damap with knobs satisfies the rule of the knobs, while :expr:`to=mo` keeps the knob terms of order :math:`p` only for the quantities of order :math:`\leq` :literal:`mo` :math:`-\,p`, e.g. for :expr:`mo=3` the first order knob terms of the tunes but not those of the detuning nor of :math:`h_{3000}`. A damap with orders per variable, :expr:`damap{xy=n, pt=m}`, needs :math:`m \leq n` (:var:`track` warns otherwise, and the chromaticities are wrong), and :math:`m` bounds the orders in :math:`p_t`, e.g. :expr:`damap{xy=5, pt=1}` gives the detuning of order 2 and the first order chromatic detuning, but not the chromaticity of order 2.

These rules were checked on the ring of four cells with sextupoles and bends of the example below. The chromaticities of order 1, 2 and 3 of the map of order 4 are compared with the derivatives at zero of the polynomial of degree 6 in :math:`p_t` through the tunes of the order-1 maps of :var:`twiss` at seven values of :literal:`deltap` (multiples of :math:`h=10^{-3}`): the relative differences are :math:`2.7\cdot 10^{-10}`, :math:`6.5\cdot 10^{-10}` and :math:`5\cdot 10^{-6}`, and decrease with :math:`h` as the finite differences (:math:`h^6`, :math:`h^6` and :math:`h^4`). With a knob on the strengths of the four focusing quadrupoles, the first order tune coefficient agrees with the Richardson extrapolation of the centred differences of the tunes to :math:`3\cdot 10^{-10}`. In a FODO cell, the knob coefficient of the octupole detuning agrees with :math:`\beta_x^2/(32\pi)` and the one of :math:`h_{3000}` and :math:`h_{1020}` of a sextupole with :math:`\beta_x^{3/2}/48` and :math:`\beta_x^{1/2}\beta_y/16` to :math:`10^{-12}`.

Radiating Maps
--------------

The one-turn map of :var:`twiss` with :literal:`radiate=true` (6D, around the closed orbit with radiation) is not symplectic: its eigenvalues have moduli

.. math::

   |\lambda_k| = e^{-\alpha_k T_0} < 1,

where :math:`\alpha_k T_0` is the damping decrement per turn of the mode :math:`k`, and :func:`normal` keeps the phases of the eigenvalues as tunes (see the tolerance :literal:`damp_tol` of :doc:`Generic Physics <mad_mod_gphys>`) and removes the damping of each mode from the optical functions, see :doc:`Optics <mad_phy_optics>`. The decrements follow the theory of the radiation damping (Robinson, Sands):

.. math::

   \alpha_k T_0 = J_k U_0/(2E)

with the partition numbers :math:`J_x = 1 - I_4/I_2`, :math:`J_y = 1`, :math:`J_\epsilon = 2 + I_4/I_2` of the synchrotron radiation integrals and the energy lost per turn :math:`U_0/E = C_\gamma\beta^3E^3 I_2/(2\pi)`, :math:`C_\gamma = 4\pi r_e/(3(m_ec^2)^3)`, hence their sum is :math:`2U_0/E` (Robinson theorem, :math:`\sum J_k = 4`).

These properties were checked on the ring of four cells with an RF cavity of the example of :doc:`Emittances <mad_cmd_emit>` (positrons of 1 GeV, :math:`U_0/E = 1.736962\cdot 10^{-5}` from :math:`I_2`). The table gives the decrements :math:`-\ln|\lambda_k|` of the order-1 map of :var:`cofind` with :literal:`radiate=true`, their relative differences to :math:`J_kU_0/(2E)`, with the integrals of :var:`twiss`, and of their sum to :math:`2U_0/E`:

.. list-table::
   :header-rows: 1
   :widths: 16 28 28 28

   * - Slices
     - Decrement
     - Value
     - Relative difference
   * - 1
     - x
     - 3.556868e-6
     - -5.5e-4
   * -
     - y
     - 8.684817e-6
     - 9.5e-7
   * -
     - t
     - 2.249759e-5
     - 8.9e-5
   * -
     - sum
     -
     - 1.2e-6
   * - 32
     - x
     - 3.558779e-6
     - -1.4e-5
   * -
     - y
     - 8.684808e-6
     - -9.8e-8
   * -
     - t
     - 2.249564e-5
     - 2.1e-6
   * -
     - sum
     -
     - -1.5e-7

The tunes of :func:`normal` are the phases of the eigenvalues, equal to those of :var:`twiss`, e.g. :math:`q_3 = 0.0027205` instead of :const:`0.0027414` without radiation, since the RF phase moves to compensate the losses. The energy offset of the closed orbit after the cavity is :math:`p_t = 8.684859\cdot 10^{-6} = U_0/(2E)` to :math:`6\cdot 10^{-6}` (32 slices), i.e. the energy sawtooth of these uniform losses is centred on the reference energy, as required at first order by the periodicity of the time of flight.

Resonance Driving Terms
-----------------------

The method :func:`analyse` expresses the nonlinear normalizing map in the phasors basis as the exponential of a vector field whose generating function

.. math::

   F = \sum f_{jklm} h_x^{+j} h_x^{-k} h_y^{+l} h_y^{-m}

(with the exponents :literal:`jklmnp` in 6D) gives the resonance driving terms :math:`f_{jklm}` (complex, sign convention of PTC), and the Hamiltonian terms

.. math::

   h_{jklm} = f_{jklm}(1 - \lambda^{m}),

where :math:`\lambda^{m}` is the product of the :math:`\lambda_j/|\lambda_j|^2` of the eigenvalues of the phasors raised to the exponents of the term, i.e. the phase factor :math:`e^{i 2\pi \nu\cdot Q}` with :math:`\nu` the resonance of the term for a symplectic map (:math:`|\lambda_j|=1`). In the phasors :math:`h_x^{\pm} = \sqrt{J_x}e^{\mp i\phi_x}` of the actions of PTC, a thin sextupole of integrated strength :literal:`knl[3]` :math:`=k_2l` gives :math:`|h_{3000}| = k_2l\,\beta_x^{3/2}/48` and :math:`|h_{1020}| = k_2l\,\beta_x^{1/2}\beta_y/16`, found to 13 digits in a FODO cell, and the detuning terms are :math:`h_{2200} = -\frac{\pi}{2}\partial q_1/\partial J_x` and :math:`h_{1111} = -\pi\,\partial q_1/\partial J_y`. Only the terms of degree :math:`\geq 3` are stored, the linear coupling terms :literal:`f1001` and :literal:`f1010` (convention of MAD-X and OMC) being given by :var:`twiss` with :literal:`coupling=true`. For the maps of rank 4 (4D, 5D), the terms in :math:`p_t` are scaled by the ratio of their total degree to their degree in the transverse variables.

The :var:`twiss` command propagates the normal form along the lattice, i.e. the RDTs at each saved position are those of the one-turn map at this position, and with :literal:`observe=1` it analyses only the observed elements, much faster for an optimization of the RDTs at one location.

Examples
--------

The following example tracks a damap of order 3 with :var:`twiss` through a ring of four cells with sextupoles, and analyses the normal form of the one-turn map at each element to propagate the RDTs :literal:`f3000` and :literal:`f1020` along the lattice. Their moduli repeat with the period of the ring, i.e. they are equal at the equivalent elements :literal:`qf0` and :literal:`qf1`:

.. code-block:: mad

    local sequence, beam, twiss, damap in MAD
    local quadrupole, sbend, sextupole in MAD.element
    local printf in MAD.utility
    local pi in math
    local els = {}
    for c=0,3 do
      els[#els+1] = quadrupole('qf'..c) { at=10*c  , l=1, k1= 0.26 }
      els[#els+1] = sextupole ('sf'..c) { at=10*c+1, l=0.3, k2= 1.0 }
      els[#els+1] = sbend     ('ba'..c) { at=10*c+1.5, l=3.5, angle=pi/4 }
      els[#els+1] = quadrupole('qd'..c) { at=10*c+5, l=1, k1=-0.26 }
      els[#els+1] = sextupole ('sd'..c) { at=10*c+6, l=0.3, k2=-1.5 }
      els[#els+1] = sbend     ('bb'..c) { at=10*c+6.5, l=3.5, angle=pi/4 }
    end
    local seq = sequence 'ring' { l=40, refer='entry', els }
    seq.beam = beam { particle='positron', energy=1 }
    local tw = twiss { sequence=seq, X0=damap{xy=3}, trkrdt={'f3000','f1020'} }
    printf("q1=%.6f dq1=%.4f dq2=%.4f\n", tw.q1, tw.dq1, tw.dq2) -- q1=1.619686 dq1=4.4881 dq2=2.9220
    for _,n in ipairs{'qf0', 'qd0', 'qf1'} do
      local i = tw:index_of(n)
      printf("%-4s |f3000|=%.4e |f1020|=%.4e\n", n, tw.f3000[i]:cabs(), tw.f1020[i]:cabs())
    end
    -- qf0  |f3000|=3.1554e-01 |f1020|=9.1344e-01
    -- qd0  |f3000|=3.8740e-01 |f1020|=6.9824e-01
    -- qf1  |f3000|=3.1554e-01 |f1020|=9.1344e-01

See also the examples of the function :func:`normal` in :doc:`Generic Physics <mad_mod_gphys>`, and of the attribute :literal:`trkrdt` in :doc:`Twiss <mad_cmd_twiss>` and in the :doc:`Guide <mad_gen_guide>`.
