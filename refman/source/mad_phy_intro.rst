Introduction
============
.. _ch.phy.intro:

This part describes the physics implemented by the commands: the reference systems, the maps of the elements used by the survey (:doc:`Geometric Maps <mad_phy_geomap>`) and by the tracking (:doc:`Dynamic Maps <mad_phy_dynmap>`), their integration (:doc:`Integrators <mad_phy_integrators>`), the closed orbit (:doc:`Orbit <mad_phy_orbit>`), the optical functions (:doc:`Optics <mad_phy_optics>`), the normal forms (:doc:`Normal Forms <mad_phy_nforms>`), the misalignments (:doc:`Misalignments <mad_phy_alignments>`), the aperture (:doc:`Aperture <mad_phy_aperture>`) and the synchrotron radiation (:doc:`Radiation <mad_phy_radiation>`).

.. _sec.phy.lrs:

Local reference system
----------------------

The local reference system :math:`(x, y, s)` follows the reference orbit: :math:`s` is the curvilinear abscissa along the reference orbit, :math:`x` is the horizontal axis, pointing outward of the ring for a bend of positive angle, and :math:`y` is the vertical axis, such that :math:`(x, y, s)` is right-handed. The bending elements curve the reference orbit in the plane :math:`(x, s)` of their tilted frame. The particles are tracked in this system with the canonical coordinates :math:`(x, p_x, y, p_y, t, p_t)` described in :doc:`Optics <mad_phy_optics>`.

.. figure:: fig/phys_refsys_loc.jpg
	:name: fig-phy-lrs
	:align: center

	Local Reference System

.. _sec.phy.grs:

Global reference system
-----------------------

The global reference system :math:`(X, Y, Z)` is a fixed Cartesian system where the :doc:`survey <mad_cmd_survey>` command places the local reference system by its position :math:`V = (X, Y, Z)` and its orientation matrix :math:`W`, whose columns are the axes :math:`x`, :math:`y` and :math:`s` in the global system. The orientation is given by the three angles :math:`\theta` (azimuth, rotation around :math:`Y`), :math:`\phi` (elevation) and :math:`\psi` (roll, rotation around :math:`s`), with

.. math::

   W = R_y(\theta) R_x(-\phi) R_z(\psi),

i.e. :expr:`W = matrix(3):rotzxy(-phi, theta, psi)`, as in MAD-X. The survey starts from the initial position :literal:`X0` and orientation :literal:`A0` (or :literal:`W0`) of its command, :math:`(0,0,0)` by default, i.e. the reference orbit starts along :math:`Z`.

.. figure:: fig/phys_refsys_glo.jpg
	:name: fig-phy-grs
	:align: center

	Global Reference System showing the global Cartesian system (:math:`X, Y, Z`) in black and the local reference system (:math:`x, y, s`) in red after translation (:math:`X_i , Y_i, Z_i`) and rotation (:math:`\theta_i,\phi_i, \psi_i`). The projections of the local reference system axes onto the	horizontal :math:`ZX` plane of the Cartesian system are figured with blue dashed	lines. The intersections of planes :math:`ys`, :math:`xy` and :math:`xs` of the local reference system with the horizontal :math:`ZX` plane of the Cartesian system are figured in green dashed lines.

Verified properties
-------------------

- **Local system:** along a survey with tilted bends and rotations starting from :math:`(\theta, \phi, \psi) = (0.5, 0.1, -0.2)`, the columns of :math:`W` satisfy :math:`x \times y = s` to :math:`3.3\cdot 10^{-16}`, i.e. :math:`(x, y, s)` is right-handed. The direction of the motion in the drifts equals the column :math:`s` to :math:`3.3\cdot 10^{-16}`.
- **Orientation of x:** the middle of a bend of 2 m and angle 0.4 is at :math:`x = -0.0997` m of its entry frame. The orbit bends toward :math:`-x` and the centre of curvature is at :math:`-x`, i.e. :math:`x` points outward of a ring of positive angles.
- **Angles:** :math:`\theta` increases toward :math:`+X` and :math:`\phi` is positive for a reference orbit going up (:math:`+Y`). The matrices :math:`R_y(\theta)`, :math:`R_x(-\phi)` and :math:`R_z(\psi)` are the matrices :math:`\Theta`, :math:`\Phi` and :math:`\Psi` of MAD-X (section Conventions of its user guide), see also the signs in :doc:`Geometric Maps <mad_phy_geomap>`.
