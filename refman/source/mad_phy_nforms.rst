.. _ch.phy.nform:

Normal Forms
============

The normal form of a one-turn map :math:`\mathcal{M}` (a damap, possibly with parameters) is computed by the function :func:`normal` of the :doc:`Generic Physics <mad_mod_gphys>` module with the method of E. Forest (PTC/FPP): :math:`\mathcal{M} = \mathcal{A}\,\mathcal{N}\,\mathcal{A}^{-1}`, where :math:`\mathcal{A}` is the normalizing map and :math:`\mathcal{N}` the normal form, i.e. an amplitude dependent rotation in each mode (with damping for a radiating map). The :doc:`twiss <mad_cmd_twiss>` command uses it to compute the tunes, the chromaticities, the normalizing map tracked along the lattice (optical functions, attribute :literal:`trkopt`) and the resonance driving terms (attribute :literal:`trkrdt`). The methods and the fields of the normal form are described in :doc:`Generic Physics <mad_mod_gphys>`.

Normalization
-------------

The normalizing map is built in three steps, :math:`\mathcal{A} = \mathcal{A}_0\,\mathcal{A}_1\,\mathcal{A}_2`:

**closed form** :math:`\mathcal{A}_0`
	The translation to the fixed point of the map, including the dispersion (dependence on :math:`p_t`) for the maps that do not change :math:`p_t` (4D, 5D).

**linear normal form** :math:`\mathcal{A}_1`
	The linear map to the Courant-Snyder basis built from the eigenvectors of the linear part, after its stabilization and symplectification (Cayley transform) controlled by the tolerances of the section Tolerances of :doc:`Generic Physics <mad_mod_gphys>`, which gives the eigentunes of the modes (assigned to the planes by their eigenvectors), the Mais-Ripken optical functions and the dispersions, see :doc:`Optics <mad_phy_optics>`.

**nonlinear normal form** :math:`\mathcal{A}_2`
	The map, expressed in the basis of the complex phasors of the modes, that removes order by order the non-resonant terms of the map, i.e. the terms of the vector field with the denominator :math:`1 - \lambda^{m}` (:math:`\lambda` the eigenvalues), while the resonant terms (the kernel, same exponents for the two phasors of each mode) remain in :math:`\mathcal{N}` and give the amplitude detuning. The resonances given in the second argument of :func:`normal` are also kept in :math:`\mathcal{N}` (normal form near a resonance), and a warning is emitted when a small denominator is met.

The computation can stop after the closed form or after the linear normal form, e.g. for the maps of order 1. The map is a damap of at least 6 variables, 6D (rank 6) or without change of :math:`p_t` (rank 4, i.e. 4D or 5D, :math:`t` and :math:`p_t` processed as parameters, coasting), with parameters (knobs) of any order.

Tunes and Detuning
------------------

The tunes of the modes are the phases of the rotations of :math:`\mathcal{N}` in units of :math:`2\pi`. Their dependence on the actions :math:`J_x`, :math:`J_y`, :math:`J_t` (amplitude detuning, PTC convention) and on :math:`p_t` are given as derivatives (the Taylor coefficients of the kernel times the factorials of the exponents), and their dependence on the parameters as Taylor coefficients. The chromaticities are the derivatives :math:`\partial^o q/\partial p_t^o`, the chromaticity of order :math:`o` needs a map of order :math:`o+1`, and the amplitude detuning of order :math:`i+j` in :math:`J_x, J_y` and :math:`k` in :math:`J_t` (6D) or in :math:`p_t` (4D, 5D) needs a map of order :math:`2(i+j+k)+1`, respectively :math:`2(i+j)+k+1`. The tune of mode 3 is positive above the transition energy and negative below, as in PTC.

Resonance Driving Terms
-----------------------

The method :func:`analyse` expresses the nonlinear normalizing map in the phasors basis as the exponential of a vector field whose generating function :math:`F = \sum f_{jklm} h_x^{+j} h_x^{-k} h_y^{+l} h_y^{-m}` (with the exponents :literal:`jklmnp` in 6D) gives the resonance driving terms :math:`f_{jklm}` (complex, sign convention of PTC), and the Hamiltonian terms :math:`h_{jklm} = f_{jklm}(1 - \lambda^{m})`, where :math:`\lambda^{m}` is the product of the :math:`\lambda_j/|\lambda_j|^2` of the eigenvalues of the phasors raised to the exponents of the term, i.e. the phase factor :math:`e^{i 2\pi \nu\cdot Q}` with :math:`\nu` the resonance of the term for a symplectic map (:math:`|\lambda_j|=1`). Only the terms of degree :math:`\geq 3` are stored, the linear coupling terms :literal:`f1001` and :literal:`f1010` (convention of MAD-X and OMC) being given by :var:`twiss` with :literal:`coupling=true`. For the maps of rank 4 (4D, 5D), the terms in :math:`p_t` are scaled by the ratio of their total degree to their degree in the transverse variables.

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
