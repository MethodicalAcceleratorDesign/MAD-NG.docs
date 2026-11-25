Dynamic Maps
============
.. _ch.phy.dynmap:

The dynamic maps integrate the particles and the damaps through the elements for the :doc:`track <mad_cmd_track>` command, i.e. also for :doc:`cofind <mad_cmd_cofind>` and :doc:`twiss <mad_cmd_twiss>`. They are written once for both, the particles (orbits) and the damaps (maps of any order, possibly parametric with knobs), from the exact Hamiltonians of the books and the reports of E. Forest and from his code PTC/FPP for most of them. They use the canonical coordinates :math:`(x, p_x, y, p_y, t, p_t)` described in :doc:`Optics <mad_phy_optics>`, with :math:`1+\delta = \sqrt{1 + 2p_t/\beta + p_t^2}`, and the strengths normalized by the reference momentum and multiplied by the charge of the particle (ions keep their charge and mass separately).

The maps of the body of the elements are composed by the schemes of the :doc:`Integrators <mad_phy_integrators>`, which also select the maps according to the model :literal:`'DKD'` or :literal:`'TKT'`. The patches and the fringe fields are applied around the body.

Body maps
---------

**drift**
	The exact drift :math:`x \leftarrow x + l\,p_x/p_z`, :math:`y \leftarrow y + l\,p_y/p_z`, :math:`t \leftarrow t - l\,(1/\beta+p_t)/p_z + l/\beta` with :math:`p_z = \sqrt{(1+\delta)^2 - p_x^2 - p_y^2}`, where the reference time of flight :math:`l/\beta` is not added when :math:`t` is the total path, i.e. with :literal:`totalpath=true` and inside the body of the RF cavities (see their attribute :literal:`no_cavity_totalpath`).

**curved drift**
	The exact drift in a curved reference of curvature :math:`h`, i.e. the rotation of the frame by the angle :math:`hl` around the :math:`y`-axis, for the model :literal:`'DKD'` of the :var:`sbend`.

**kick**
	The kick of the multipoles :literal:`knl` and :literal:`ksl` of the element (including its strengths :literal:`k0`, :literal:`k1`, ... converted to integrated strengths, and the field errors), i.e. the transverse field :math:`B_y + iB_x = \sum_n (k_n + i k_{sn}) (x+iy)^n/n!` integrated over the length of the step. In a curved reference, the kick includes the curvature terms of the exact Hamiltonian and the multipoles of the curved field expanded up to the order :literal:`secnmul` (element or command attribute). For a thin element with an :literal:`angle` (e.g. a :var:`multipole`), the kick is applied between two exact half rotations of the frame :math:`R_y(\alpha/2)`, as in the survey, which is the symmetric splitting of the exact thin bend :math:`\exp(:\alpha x (1-p_z):)` with an error :math:`O(\alpha^3)`, e.g. :math:`1.1\cdot 10^{-4}` on the coefficients of the map up to order :const:`4` for :math:`\alpha = 0.02` and :math:`1.4\cdot 10^{-5}` for :math:`\alpha=0.01`, see the example of :literal:`exppb` in :doc:`DAmap <mad_mod_diffmap>`.

**sbend**
	The exact map of the sector bending magnet with the dipole field :math:`k_0` in the curved reference, without expansion, used by the model :literal:`'TKT'`, the other multipoles being in the kicks.

**rbend**
	The exact map of the bending magnet with a straight field (parallel faces), used by the model :literal:`'TKT'` for :literal:`straight_field=true`.

**quadrupole**
	The model :literal:`'TKT'` splits the exact Hamiltonian into its quadratic part :math:`-(1+\delta) + (p_x^2+p_y^2)/(2(1+\delta)) + k_1(x^2-y^2)/2`, solved exactly with the momentum dependent focusing for the normal and skew (rotated frame) quadrupoles, and the residual part of the exact drift, of order :math:`(p_x^2+p_y^2)^2/(1+\delta)^3`, integrated with the kicks of the other multipoles. The linear optics and its chromatic dependence are hence exact at all orders of the damaps, and the slices only integrate the residual drift and the multipoles, e.g. :const:`7e-12` on :math:`x` between one slice of method :const:`2` and :const:`256` slices of method :const:`8` for :math:`l=1`, :math:`k_1=0.5`, :math:`x=-y=10^{-3}`, :math:`p_x=2p_y=2\cdot 10^{-4}`, :math:`p_t=10^{-2}`. A quadrupole with a dipole field :literal:`k0` (or an :literal:`angle` with :literal:`fastmap=true`, see :doc:`Integrators <mad_phy_integrators>`) uses instead the paraxial thick map at :math:`\delta=0` with the focusing :math:`k_1+h k_0` and the dispersion linear in :math:`p_t`, as the matrices of PTC (:literal:`GETMAT7R`), the chromatic focusing being in the kicks through the residual of the exact drift. It converges with the slices, e.g. :const:`2.7e-7` on :math:`p_x` for one slice of method :const:`2` and :const:`1.7e-8` for :const:`4` slices, for the same quadrupole at :math:`x=10^{-3}` and :math:`p_t=10^{-2}`.

**solenoid**
	The exact map of the solenoid field :literal:`ks` (with the integrated field :literal:`ksi`), the multipoles being in the kicks.

**elseparator**
	The exact map of the electrostatic field :math:`(e_x, e_y)` from :literal:`ex`, :literal:`ey` (or :literal:`exl`, :literal:`eyl` integrated), with the thin limit at first order in the voltage for a zero length.

**rfcavity**, **crabcavity**
	The energy kick :math:`p_t \leftarrow p_t + \frac{qV}{P_0c}\sin(\phi - \omega t)` with :math:`\phi = 2\pi\,\text{lag}` (shifted by :math:`-\pi/2` for the :var:`crabcavity`) and :math:`\omega = 2\pi f/c`, and the transverse kicks of the multipoles and of the Bessel expansion of the field (:literal:`n_bessel`) when present. The attribute :literal:`rfdf` of the particles shifts the frequency by :math:`f(1+\text{rfdf})` keeping the absolute phase, e.g. for the chromaticity measured by an RF frequency shift.

**ackicker**, **wire**, **beambeam**, **nllens**
	The kicks of an AC dipole or quadrupole with ramps, of a current carrying wire, of a Gaussian opposite bunch (4D or 6D with :literal:`bb6D`), and of a nonlinear lens, see :doc:`Elements <mad_gen_elements>`.

**linmap**, **genmap**
	The linear map built from two sets of optical functions, and the generic map given by a damap, see :doc:`Elements <mad_gen_elements>`.

Patches
-------

The patches :literal:`xrotation`, :literal:`yrotation`, :literal:`srotation`, :literal:`translate` and :literal:`changeref` are the exact maps of the changes of frame of the :doc:`Geometric Maps <mad_phy_geomap>`, i.e. the rotations of the frame (drift to the rotated plane) and the translations (exact drift to the shifted plane), with the same dependence on the directions. The :literal:`changedir` patch reverses the direction of the elements, and the :literal:`changenrj` patch changes the reference energy of the beam by :literal:`dnrj` and rescales the momenta of the particles attached to the reference beam. The tilt and the misalignments of the elements use the same maps around the body.

Fringe fields
-------------

The fringe fields are applied at the ends of the body, in the tilted frame of the element, according to the bits of the attribute :literal:`fringe` of the element restricted by the bits of the attribute :literal:`fringe` of the command (:const:`true` keeps all the bits, :const:`false` none), see :ref:`Flags <sec.elm.flgs>` of the chapter :doc:`Elements <mad_gen_elements>`. The attributes :literal:`kill_ent_fringe` and :literal:`kill_exi_fringe` of the elements remove them at the entry or at the exit. In the order of the forward entry (reversed at the exit):

**pole face rotation**
	The rotation of the frame by the pole face angle :literal:`e1` (resp. :literal:`e2`) of the bending elements, and the exact map of the pole face curvature :literal:`h1` (resp. :literal:`h2`).

**bend** (flag :literal:`fringe.bend`)
	The fringe field of the dipole field of finite extent :math:`2\,\text{hgap}\cdot\text{fint}` (resp. :literal:`fintx`, :literal:`fint` if :const:`false`), through second order in the field strength. At normal incidence its vertical focusing is :math:`k_0^2\,2\,\text{hgap}\cdot\text{fint}/(1+\delta)`, i.e. it varies as the inverse of the momentum, as given by the integration of the Lorentz force through a soft fringe. PTC (FPP) takes this term proportional to :math:`p_z` instead, i.e. both agree on momentum and differ by a relative :math:`2\delta` off momentum.

**mult** (flag :literal:`fringe.mult`)
	The hard-edge fringe fields of the multipoles up to the order :literal:`frngmax` (element or command attribute, default :const:`2`, i.e. quadrupoles).

**qsad** (flag :literal:`fringe.qsad`)
	The quadrupole fringe field of SAD with the parameters :literal:`f1` and :literal:`f2` (Lee-Whiting formula); the flag includes the bit of :literal:`fringe.mult`.

**wedge**
	The rotation of the frame back to the reference of the body, with the exact dipole map of the wedge, and for the bending elements with a quadrupole field and pole face angles, the wedge correction of the quadrupole field.

**solen** (flag :literal:`fringe.solen`)
	The fringe fields of the solenoid, hard-edge (identity in canonical coordinates) or soft-edge with :literal:`sol_fringe` (T. Gorlov), see the :var:`solenoid` element.

**rfcav** (flag :literal:`fringe.rfcav`)
	The transverse kicks and the energy change of the longitudinal field at the ends of the RF cavity.

The true parallel :var:`rbend` adds the displacement of its body relative to the chord at the ends.

Module
------

The module :literal:`MAD.dynmap` provides the maps called by the schemes as :literal:`map(elm, mflw, lw, istp)` with the length weight :literal:`lw` and the step index :literal:`istp`: the drifts and kicks :literal:`strex_drift`, :literal:`strex_kick`, :literal:`strex_kickhs` (straight), :literal:`curex_drift`, :literal:`curex_kick` (curved), :literal:`sbend_thick`, :literal:`sbend_kick`, :literal:`rbend_thick`, :literal:`rbend_kick`, :literal:`quad_thick`, :literal:`quad_kick`, :literal:`quad_thicks`, :literal:`quad_kicks` (skew), :literal:`quad_thickh`, :literal:`quad_kickh` (combined), :literal:`solen_thick`, :literal:`esept_thick`, :literal:`esept_kick`, :literal:`rfcav_kick`, :literal:`rfcav_kickn`, :literal:`acdip_kick`, :literal:`acquad_kick`, :literal:`wire_kick`, :literal:`bbeam_kick`, :literal:`bbeam_kick6D`, :literal:`nllens_kick`, :literal:`linm_thin` and :literal:`genm_thick`; the patches :literal:`xrotation`, :literal:`yrotation`, :literal:`srotation`, :literal:`tilt`, :literal:`translate`, :literal:`changeref`, :literal:`changedir`, :literal:`changenrj`, :literal:`misalign` and :literal:`asmframe`; the fringe fields :literal:`strex_fringe`, :literal:`curex_fringe`, :literal:`solen_fringe`, :literal:`rfcav_fringe` and :literal:`dipeg_fringe`; the fields of the multipoles :literal:`bxby(nmul, knl, ksl, x, y)` and :literal:`bxbyh` (curved); and the *table* :literal:`fringe` of the flags.

Examples
--------

The following example compares the tracking of a quadrupole with and without its multipole fringe fields:

.. code-block:: mad

    local sequence, beam, track in MAD
    local quadrupole in MAD.element
    local fringe in MAD.dynmap
    local printf in MAD.utility
    local seq = sequence 'line' { l=2, refer='entry',
      quadrupole 'q' { at=0.5, l=1, k1=0.5, fringe=fringe.mult } }
    seq.beam = beam { particle='proton', energy=1 }
    local X0 = {x=1e-2, y=1e-2}
    local t1 = track { sequence=seq, X0=X0 }
    local t0 = track { sequence=seq, X0=X0, fringe=false }
    printf("%.6e %.6e\n", t1.px[#t1], t0.px[#t0]) -- -4.593954e-03 -4.593623e-03
    printf("%d %d %d\n", fringe.bend, fringe.mult, fringe.comb) -- 1 2 3
