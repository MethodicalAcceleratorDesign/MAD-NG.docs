Geometric Maps
==============
.. _ch.phy.geomap:

The geometric maps move the global position :math:`V` and the orientation matrix :math:`W` of the local reference system through the elements, see the :ref:`Global reference system <sec.phy.grs>`. They are used by the :doc:`survey <mad_cmd_survey>` command, which integrates the elements by slices as the :doc:`track <mad_cmd_track>` command does, see :doc:`Integrators <mad_phy_integrators>`, such that the survey and the tracking see the same frames at the same slices.

A thick slice of length :math:`l` moves the frame by :math:`V \leftarrow V + W V_e` and :math:`W \leftarrow W W_e`, where the displacement :math:`V_e` and the rotation :math:`W_e` in the local frame depend on the geometry of the element:

**straight**
	:math:`V_e = (0, 0, l)` and :math:`W_e = I`, for the elements without :literal:`angle`.

**curved**
	:math:`V_e = (\rho(\cos\alpha - 1), 0, \rho\sin\alpha)` and :math:`W_e = R_y(-\alpha)` with :math:`\alpha` the angle of the slice and :math:`\rho = l/\alpha`, for the :var:`sbend` and the elements with an :literal:`angle` and :literal:`straight_field=false`, e.g. the :var:`rbend` by default (:literal:`straight_field=true_rbend`, :literal:`true_rbend=false`).

**thin**
	:math:`V_e = 0` and :math:`W_e = R_y(-\alpha)`, for the elements of zero length with an :literal:`angle`, e.g. a :var:`multipole`.

**rectangular**
	The straight body of length the chord :math:`2\rho\sin(\alpha/2)` between two rotations :math:`R_y(-\alpha/2)` at the entry and the exit, for the elements with an :literal:`angle` and :literal:`straight_field=true`, e.g. the :var:`rbend` with :literal:`true_rbend=true`. If :literal:`e1` (resp. :literal:`e2`) is :const:`false`, the *true parallel* rbend has :math:`e_1+e_2=\alpha`, a body of length the chord times :math:`\cos(\alpha/2-e_2)` (resp. :math:`\cos(\alpha/2-e_1)`), and a translation and a rotation at the entry (resp. exit) that join the chord.

The elements that have no curved map in the tracking (:var:`solenoid`, :var:`wiggler`, kickers, :var:`elseparator`, :var:`rfcavity`, :var:`ackicker`, :var:`wire`, :var:`nllens`, :var:`beambeam`) are straight and ignore their :literal:`angle`, as in the tracking.

The patches change the frame without slices:

**xrotation**, **yrotation**, **srotation**
	:math:`W \leftarrow W R_x(\phi)`, :math:`W \leftarrow W R_y(\theta)` and :math:`W \leftarrow W R_z(\psi)` with the :literal:`angle` of the element.

**translate**
	:math:`V \leftarrow V + W (dx, dy, dz)`.

**changeref**
	The translation :math:`(dx, dy, dz)` followed by the rotation :math:`R = R_y(\theta) R_x(-\phi) R_z(\psi)` of the angles :literal:`dtheta`, :literal:`dphi` and :literal:`dpsi`, i.e. :math:`V \leftarrow V + W T` and :math:`W \leftarrow W R`.

**changedir**
	The reversal of the direction of the element (:math:`e_{\text{dir}} \leftarrow -e_{\text{dir}}`), without change of the frame.

**changenrj**
	No change of the frame.

The tilt of the elements rotates the frame by :math:`R_z(\text{tilt})` around the body, i.e. the curvature of a tilted bending element is in the tilted plane, and the misalignments move the frame from the global frame to the element frame at the entry and back at the exit, see :ref:`Misalignment <sec.elm.misalign>` of the chapter :doc:`Elements <mad_gen_elements>`.

The :doc:`Dynamic Maps <mad_phy_dynmap>` of the misalignments, of the tilt and of the patches are the exact inverses, on the side of the particles, of these changes of frame, hence the survey and the tracking with :literal:`misalign=true` give a continuous physical ray: the point :math:`V + W\,(x, y, 0)` and the direction :math:`W\,(p_x, p_y, p_z)` built from the rows of the same element and slice of the two *mtables* do not change through the patches, while the local orbit :math:`(x, p_x, y, p_y)` jumps. E.g. for a tilted quadrupole, :var:`sbend` and :var:`rbend` misaligned by :math:`(dx, dy, dz, d\theta, d\phi, d\psi) = (1, -0.5, 2, 1, -2, 3)\cdot 10^{-3}`, the ray is continuous to :math:`10^{-16}` for :math:`e_{\text{dir}}=\pm 1` while :math:`x` jumps by :math:`3\cdot 10^{-3}`. The examples :literal:`ex-survey-*` and :literal:`ex-track-*` of MAD-NG check this property for all the kinds of elements, the sub-elements, the assemblies and an LHC cell, forward and backward.

Directions
----------

The lengths of the maps are multiplied by the survey direction :math:`s_{\text{dir}}` and the curvatures by the element direction :math:`e_{\text{dir}}`. The angles of :literal:`xrotation` and :literal:`yrotation` and the angles :literal:`dtheta` and :literal:`dphi` of :literal:`changeref` are multiplied by :math:`e_{\text{dir}}` (and :math:`s_{\text{dir}}`), while the tilt, :literal:`srotation`, the translations (:literal:`translate`, :literal:`dx`, :literal:`dy`, :literal:`dz` of :literal:`changeref`), the angle :literal:`dpsi` of :literal:`changeref` and the misalignments do not depend on :math:`e_{\text{dir}}`, see :ref:`Directions and misalignments <sec.elm.directions>` in the chapter :doc:`Elements <mad_gen_elements>`. The backward survey (:math:`s_{\text{dir}}=-1`) applies the inverse maps in the reverse order.

Module
------

The module :literal:`MAD.geomap` provides the maps called by :var:`survey` as :literal:`map(elm, mflw, lw)` with the element, the map flow and the length weight: the body maps :literal:`strex_thick` (straight), :literal:`curex_thick` (curved) and :literal:`curex_thin` (thin bend), the patches :literal:`xrotation`, :literal:`yrotation`, :literal:`srotation`, :literal:`translate`, :literal:`changeref`, :literal:`changedir`, :literal:`changenrj` and :literal:`mistilt` (tilt of the elements), and the misalignments :literal:`misalign`, :literal:`misassment`, :literal:`misassmset` and :literal:`misassmexi` (assemblies).

Examples
--------

The following example surveys a bend, a translation and a rotation around :math:`s`:

.. code-block:: mad

    local sequence, survey in MAD
    local sbend, srotation, translate in MAD.element
    local printf in MAD.utility
    local pi in math
    local seq = sequence 'line' { l=4, refer='entry',
      sbend 'b' { at=0, l=1, angle=pi/2 },
      translate 'tr' { at=2, dx=0.1 },
      srotation 'sr' { at=3, angle=pi/2 },
    }
    local t = survey { sequence=seq, observe=0 }
    for _,i in ipairs{2,4,6} do
      printf("%s %.4f %.4f %.4f %.4f\n", t[i].name, t.x[i], t.z[i], t.theta[i],
             t.psi[i])
    end                                 -- b -0.6366 0.6366 -1.5708 0.0000
                                        -- tr -1.6366 0.7366 -1.5708 0.0000
                                        -- sr -2.6366 0.7366 -1.5708 1.5708
