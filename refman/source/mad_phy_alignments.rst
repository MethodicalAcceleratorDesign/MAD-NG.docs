.. _ch.phy.align:

Misalignments
=============

The misalignments move the frame of an element relative to its position in the sequence by the translations :literal:`dx`, :literal:`dy`, :literal:`dz` [m] and the rotations :literal:`dtheta`, :literal:`dphi`, :literal:`dpsi` [rad] defined in :ref:`Misalignment <sec.elm.misalign>` of the chapter :doc:`Elements <mad_gen_elements>`. They are used by the :doc:`survey <mad_cmd_survey>` command to compute the positions of the misaligned elements, and by the :doc:`track <mad_cmd_track>` command (hence :var:`cofind` and :var:`twiss`) to compute the orbit and the optics of the misaligned lattice.

Kinds of misalignments
----------------------

Two kinds of misalignments are summed component by component before being applied:

**permanent**
	The misalignments always applied, given by the attribute :literal:`misalign` of the element, or otherwise by the permanent placements of the sequence set by :literal:`seq:misalign('place', ...)` and read by :literal:`seq:align(idx)`.

**errors**
	The alignment errors of the sequence, set by :literal:`seq:misalign(...)` or by the :doc:`errors <mad_cmd_errors>` command and read by :literal:`seq:ealign(idx)`, applied only by the commands with :literal:`misalign=true`.

The errors belong to each occurrence of an element in the sequence, while the attribute :literal:`misalign` is shared by the occurrences of the element. The sub-elements have only their own attribute :literal:`misalign`. The longitudinal translation is named :literal:`dz` (:literal:`ds` in MAD-X, ignored with a warning).

Maps
----

At the entry of the element, the misalignment moves the frame from the reference frame to the element frame by the translation :math:`(dx, dy, dz)` followed by the rotation :math:`R = R_y(\theta) R_x(-\phi) R_z(\psi)` of the angles :literal:`dtheta`, :literal:`dphi`, :literal:`dpsi`. At the exit, the inverse transformation is applied around the body of the element, i.e. taking into account its length and its curvature, such that the frame returns to the reference frame at the exit of the element in the sequence. The tilt of the element is applied inside the misaligned frame. The misalignments do not depend on the direction of the elements, and the backward tracking inverts the transformations, see :ref:`Directions and misalignments <sec.elm.directions>`. The survey applies the same transformations to the global frame, see :doc:`Geometric Maps <mad_phy_geomap>`, and the tracking applies the exact maps of the patches, see :doc:`Dynamic Maps <mad_phy_dynmap>`.

.. _sec.phy.align.asm:

Assemblies
----------

An :var:`assembly` groups elements that are misaligned together as a rigid body, e.g. the magnets of a girder or the two apertures of a twin magnet:

.. code-block:: mad

    local seq = sequence 'line' { l=10, refer='entry',
      assembly 'g' { at=3, l=2, misalign={dx=1e-3},
        quadrupole 'q1' { at=3.5, l=0.5, k1=0.1 }, marker 'm' { at=4.5 } },
    }

The elements of the assembly are inserted in the sequence between two occurrences of the assembly marking its entry and its exit, at their positions in the sequence (not relative to the assembly), and the assembly must have a positive length. The misalignment of the assembly (its attribute :literal:`misalign`, or the errors of its entry in the sequence) moves the frame of the whole assembly at its entry, the frame being computed by the survey of its content up to its exit, and the elements inside keep their own misalignments relative to this frame. The assembly and its content share a frame that does not depend on the direction of the elements.

An assembly can hold a *list* of elements per sequence, named by the name of the sequence, e.g. :expr:`assembly 'mb' { l=15, lhcb1={...}, lhcb2={...} }`, to share the same assembly between several sequences. The attribute :literal:`misalign` of such a named list gives the position of this line in the frame of the assembly, e.g. the horizontal offset of a beam in a twin aperture magnet, such that the misalignments of the assembly (e.g. a roll :literal:`dpsi`) act around the axis of the assembly.

Examples
--------

The following example misaligns an assembly and shows the positions of its elements given by the survey:

.. code-block:: mad

    local sequence, survey in MAD
    local quadrupole, assembly, marker in MAD.element
    local seq = sequence 'line' { l=10, refer='entry',
      assembly 'g' { at=3, l=2, misalign={dx=1e-3},
        quadrupole 'q1' { at=3.5, l=0.5, k1=0.1 }, marker 'm' { at=4.5 } },
    }
    local t = survey { sequence=seq, misalign=true }
    for i=1,#t do print(t:getcol'name'[i], t.s[i], t.x[i]) end
    -- g 3 0.001 (entry), q1 4 0.001, m 4.5 0.001, g 5 0 (exit), ...

Verified properties
-------------------

The maps of the misalignments were checked against exact properties (proton of 2 GeV at :math:`(x, p_x, y, p_y, t, p_t) = (2\cdot 10^{-3}, -3\cdot 10^{-4}, 10^{-3}, 2\cdot 10^{-4}, 10^{-3}, 10^{-3})`, :literal:`misalign=true`):

- **Field-free element:** a particle moves on a straight line whatever the placement of a field-free element, hence a misaligned drift of 2 m must give a plain drift. It does to :math:`1.1\cdot 10^{-15}` on the six coordinates (in m and rad) for each of :literal:`dx`, :literal:`dy`, :literal:`dz`, :literal:`dtheta`, :literal:`dphi` and :literal:`dpsi` from :math:`10^{-3}` to :math:`0.3`, for the six together from :math:`10^{-3}` to :math:`0.2`, and for :literal:`dir=-1`. With the six together at :math:`0.3`, the particle is further than 1 m from the axis of the element and is lost.
- **Translation:** a quadrupole displaced by :math:`(dx, dy)` gives exactly the map :math:`M(X-d)+d` of the quadrupole :math:`M` centred on the displaced axis.
- **Roll:** the roll :literal:`dpsi` of a straight element gives exactly its :literal:`tilt` of the same angle.
- **Displaced quadrupole:** the closed orbits below are those of a ring of eight cells of 9 m (protons of 20 GeV, tunes 2.444 and 1.800), with quadrupoles of 0.5 m, :math:`k_1=\pm 0.6`, sector bends of 2 m and :math:`2\pi/16`, drifts of 1 m, and the thin element at the end of the last cell. The closed orbit of :var:`twiss` is compared at all the elements with the orbit :math:`x = \theta\sqrt{\beta\beta_0}\cos(2\pi|\mu-\mu_0|-\pi Q)/(2\sin\pi Q)` of a kick :math:`\theta`, computed from the optics without misalignment. A thin quadrupole of strength :literal:`knl[2]` :math:`=k_1l=0.02` displaced by :literal:`dx` (:literal:`dy`) is the quadrupole centred on the displaced axis, i.e. its closed orbit is the one of the kick :math:`\theta = k_1l\,dx` (:math:`-k_1l\,dy`) in the optics with the quadrupole. The table gives the largest difference relative to the largest orbit, also with the angle of all the bends divided by 10 and 100:

  .. list-table:: Closed orbit of a displaced thin quadrupole versus the formula of the kick.
     :header-rows: 1
     :widths: 34 30 36

     * - Displacement
       - Angle of the bends
       - Largest relative difference
     * - :math:`dx=10^{-4}` m
       - 1
       - 2.7e-6
     * -
       - 1/10
       - 4.5e-7
     * -
       - 1/100
       - 4.4e-8
     * - :math:`dx=10^{-3}` m
       - 1
       - 2.7e-5
     * - :math:`dy=10^{-4}` m
       - 1
       - 7.6e-12
     * - :math:`dy=10^{-3}` m
       - 1
       - 7.6e-10

  The horizontal difference is the second order orbit due to the geometric nonlinearity of the sector bends: it is proportional to :math:`dx` and vanishes with the curvature. The vertical one grows as :math:`dy^2` (kinematic terms of the exact maps).
- **Rolled bend:** a thin bend of angle :math:`\alpha` (:var:`multipole` with :literal:`knl[1]` and :literal:`angle` equal to :math:`\alpha`) rolled by :literal:`dpsi` gives, in the same ring, the closed orbit of the vertical kick :math:`\theta=-\alpha\,\text{dpsi}`, i.e. the deflection :math:`-\alpha` along :math:`x` rotates with the magnet. The difference grows as :math:`\alpha^2` (splitting of the thin bend, see :doc:`Dynamic Maps <mad_phy_dynmap>`):

  .. list-table:: Closed orbit of a rolled thin bend versus the formula of the kick.
     :header-rows: 1
     :widths: 34 30 36

     * - :math:`\alpha` [rad]
       - dpsi [rad]
       - Largest relative difference
     * - 0.02
       - 1e-4
       - 5.0e-5
     * -
       - 1e-3
       - 5.0e-5
     * - 0.002
       - 1e-4
       - 5.0e-7
     * -
       - 1e-3
       - 6.7e-7

The continuity of the global ray between :var:`survey` and :var:`track` through the misaligned elements, the tilts and the patches is checked in :doc:`Geometric Maps <mad_phy_geomap>`.
