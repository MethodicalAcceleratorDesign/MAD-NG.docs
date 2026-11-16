.. _ch.phy.nform:

Normal Forms
============

The normal form of a one-turn map :math:`\mathcal{M}` (a damap, possibly with parameters) is computed by the function :func:`normal` of the :doc:`Generic Physics <mad_mod_gphys>` module with the method of E. Forest (PTC/FPP): :math:`\mathcal{M} = \mathcal{A}\,\mathcal{N}\,\mathcal{A}^{-1}`, where :math:`\mathcal{A}` is the normalizing map and :math:`\mathcal{N}` the normal form, i.e. an amplitude dependent rotation in each mode (with damping for a radiating map). The :doc:`twiss <mad_cmd_twiss>` command uses it to compute the tunes, the chromaticities, the normalizing map tracked along the lattice (optical functions, attribute :literal:`trkopt`) and the resonance driving terms (attribute :literal:`trkrdt`). The methods and the fields of the normal form are described in :doc:`Generic Physics <mad_mod_gphys>`.

Normalization
-------------

The normalizing map is built in three steps, :math:`\mathcal{A} = \mathcal{A}_0\,\mathcal{A}_1\,\mathcal{A}_2`:

**closed form** :math:`\mathcal{A}_0`
	The translation to the fixed point of the map, including the dispersion (dependence on :math:`p_t`) for the 4D and 5D maps.

**linear normal form** :math:`\mathcal{A}_1`
	The linear map to the Courant-Snyder basis built from the eigenvectors of the linear part, which gives the eigentunes of the modes (assigned to the planes by their eigenvectors), the Mais-Ripken optical functions and the dispersions, see :doc:`Optics <mad_phy_optics>`.

**nonlinear normal form** :math:`\mathcal{A}_2`
	The map, expressed in the basis of the complex phasors of the modes, that removes order by order the non-resonant terms of the map, i.e. the terms of the vector field with the denominator :math:`1 - \lambda^{m}` (:math:`\lambda` the eigenvalues), while the resonant terms (the kernel, same exponents for the two phasors of each mode) remain in :math:`\mathcal{N}` and give the amplitude detuning. The resonances given in the second argument of :func:`normal` are also kept in :math:`\mathcal{N}` (normal form near a resonance), and a warning is emitted when a small denominator is met.

The computation can stop after the closed form or after the linear normal form, e.g. for the maps of order 1. The map can be 4D, 5D (coasting, :math:`p_t` as parameter), 56D or 6D, with parameters (knobs) of any order.

Tunes and Detuning
------------------

The tunes of the modes are the phases of the rotations of :math:`\mathcal{N}` in units of :math:`2\pi`, and their dependence on the actions :math:`J_x`, :math:`J_y`, :math:`J_t` (amplitude detuning, PTC convention) and on the parameters are the Taylor coefficients of the kernel. The chromaticities are the coefficients of the dependence of the tunes on :math:`p_t`, i.e. the chromaticity of order :math:`o` needs a map of order :math:`o+1`, and the amplitude detuning of order :math:`i+j+k` in the actions needs a map of order :math:`2(i+j+k)+1`. The tune of mode 3 is positive above the transition energy and negative below, as in PTC.

Resonance Driving Terms
-----------------------

The method :func:`analyse` expresses the nonlinear normalizing map in the phasors basis as the exponential of a vector field whose generating function :math:`F = \sum f_{jklm} h_x^{+j} h_x^{-k} h_y^{+l} h_y^{-m}` (with the exponents :literal:`jklmnp` in 6D) gives the resonance driving terms :math:`f_{jklm}` (complex, sign convention of PTC), and the Hamiltonian terms :math:`h_{jklm} = f_{jklm}(1 - \lambda^{m})`, where :math:`\lambda^{m}` is the product of the eigenvalues of the phasors raised to the exponents of the term, i.e. a phase factor :math:`e^{i 2\pi \nu\cdot Q}` with :math:`\nu` the resonance of the term (normalized by the damping for a radiating map). Only the terms of degree :math:`\geq 3` are stored, the linear coupling terms :literal:`f1001` and :literal:`f1010` (convention of MAD-X and OMC) being given by :var:`twiss` with :literal:`coupling=true`. For the 5D and 56D maps, the terms in :math:`p_t` are scaled accordingly to the variables.

The :var:`twiss` command propagates the normal form along the lattice, i.e. the RDTs at each saved position are those of the one-turn map at this position, and with :literal:`observe=1` it analyses only the observed elements, much faster for an optimization of the RDTs at one location.

Examples
--------

See the examples of the function :func:`normal` in :doc:`Generic Physics <mad_mod_gphys>`, and of the attribute :literal:`trkrdt` in :doc:`Twiss <mad_cmd_twiss>` and in the :doc:`Guide <mad_gen_guide>`.
