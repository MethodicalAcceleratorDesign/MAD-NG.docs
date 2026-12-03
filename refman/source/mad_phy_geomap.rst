Geometric Maps
==============
.. _ch.phy.geomap:

The geometric maps move the global position :math:`V` and the orientation matrix :math:`W` of the local reference system through the elements, see the :ref:`Global reference system <sec.phy.grs>`. They are used by the :doc:`survey <mad_cmd_survey>` command, which integrates the elements by slices as the :doc:`track <mad_cmd_track>` command does, see :doc:`Integrators <mad_phy_integrators>`, such that the survey and the tracking see the same frames at the same slices.

A thick slice of length :math:`l` moves the frame by :math:`V \leftarrow V + W V_e` and :math:`W \leftarrow W W_e`, where the displacement :math:`V_e` and the rotation :math:`W_e` in the local frame depend on the geometry of the element:

**straight**
	:math:`V_e = (0, 0, l)` and :math:`W_e = I`, for the elements without :literal:`angle`.

**curved**
	The displacement and the rotation

	.. math::

	   V_e = (\rho(\cos\alpha - 1), 0, \rho\sin\alpha), \qquad W_e = R_y(-\alpha),

	with :math:`\alpha` the angle of the slice and :math:`\rho = l/\alpha`, for the :var:`sbend` and the elements with an :literal:`angle` and :literal:`straight_field=false`, e.g. the :var:`rbend` by default (:literal:`straight_field=true_rbend`, :literal:`true_rbend=false`).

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
	The translation :math:`(dx, dy, dz)` followed by the rotation

	.. math::

	   R = R_y(\theta) R_x(-\phi) R_z(\psi)

	of the angles :literal:`dtheta`, :literal:`dphi` and :literal:`dpsi`, i.e. :math:`V \leftarrow V + W T` and :math:`W \leftarrow W R`.

**changedir**
	The reversal of the direction of the element (:math:`e_{\text{dir}} \leftarrow -e_{\text{dir}}`), without change of the frame.

**changenrj**
	No change of the frame.

The tilt of the elements rotates the frame by :math:`R_z(\text{tilt})` around the body, i.e. the curvature of a tilted bending element is in the tilted plane, and the misalignments move the frame from the global frame to the element frame at the entry and back at the exit, see :ref:`Misalignment <sec.elm.misalign>` of the chapter :doc:`Elements <mad_gen_elements>`.

The :doc:`Dynamic Maps <mad_phy_dynmap>` of the misalignments, of the tilt and of the patches are the exact inverses, on the side of the particles, of these changes of frame, hence the survey and the tracking with :literal:`misalign=true` give a continuous physical ray: the point :math:`V + W\,(x, y, 0)` and the direction :math:`W\,(p_x, p_y, p_z)` built from the rows of the same element and slice of the two *mtables* do not change through the patches, while the local orbit :math:`(x, p_x, y, p_y)` jumps. E.g. for a line of 10 m with a quadrupole (:math:`l=1`, :math:`k_1=0.2`, tilt 0.3 at 1 m), an :var:`sbend` (:math:`l=2`, angle 0.1, tilt 0.2 at 3 m) and an :var:`rbend` (:math:`l=2`, angle 0.1, tilt -0.2 at 6 m), all misaligned by :math:`(dx, dy, dz, d\theta, d\phi, d\psi) = (1, -0.5, 2, 1, -2, 3)\cdot 10^{-3}`, and a proton of 10 GeV starting at :math:`(x, p_x, y, p_y) = (1, 0.1, -0.5, 0.2)\cdot 10^{-3}`, the jumps of the ray at the entries and exits are below :math:`3\cdot 10^{-16}` for :math:`e_{\text{dir}}=\pm 1` while :math:`x` jumps by up to :math:`4\cdot 10^{-3}`. The examples :literal:`ex-survey-*` and :literal:`ex-track-*` of MAD-NG check this property for all the kinds of elements, the sub-elements, the assemblies and an LHC cell, forward and backward.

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

Conventions and accuracy
------------------------

**Signs**
	A positive :literal:`angle` bends toward :math:`-x`, i.e. to the right seen from above (:math:`+Y`), and decreases :math:`\theta` by the angle, hence a ring of positive angles turns clockwise seen from above and ends at :math:`\theta=-2\pi`. With :literal:`tilt=pi/2`, a positive angle bends toward :math:`-y` and decreases :math:`\phi`, e.g. a :var:`sbend` of length 1 m and angle 0.1 gives :math:`y=-0.04996` m, :math:`\phi=-0.1` and :math:`\psi=0` at its exit, the tilt being undone. A positive angle of :literal:`xrotation` turns the reference toward :math:`-y` (:math:`\phi` decreases by the angle), of :literal:`yrotation` toward :math:`+x` (:math:`\theta` increases by the angle, opposite to a bend of the same angle) and of :literal:`srotation` increases :math:`\psi`.

**Geometry**
	The survey has no beam: the maps depend only on the lengths, the angles, the tilts, the patches and the misalignments, not on the strengths, the energy or the charge. A strength that does not match the angle, e.g. :math:`k_0 \ne \text{angle}/l`, changes the orbit of the tracking, not the survey. The exit frame of a bending element depends only on its :literal:`l` and :literal:`angle`: the :var:`sbend`, the :var:`rbend`, the :var:`rbend` with :literal:`true_rbend=true`, the true parallel :var:`rbend` and the thick multipoles with an :literal:`angle` give the same exit frame, e.g. the same :math:`x`, :math:`z` and :math:`\theta` to :math:`10^{-16}` for :math:`l=2` m and an angle of 0.2. They differ only inside the element, at the slices: the frame follows the arc for the curved geometry and the chord for the rectangular one. In the true parallel geometry, the straight body is rotated by :math:`e_1` with respect to the entry direction. It is displaced, perpendicularly to itself, by :math:`c\,|\sin((e_2-e_1)/2)|` with :math:`c=2\rho\sin(\alpha/2)` the chord. The displacement is at the entry if :literal:`e1` is :const:`false` (a patch between the rows of the slices :literal:`-3` and :literal:`0`) and at the exit otherwise (between the rows of the last slice and :literal:`-4`). E.g. :math:`l=2` m, :math:`\alpha=0.2` and :math:`e_2=0.05` give :math:`\theta=-0.15` and a displacement of 0.0998 m in the body.

**Body killed**
	An element with :literal:`kill_body=true` has no body in the survey, as in the tracking: its patches, tilt and misalignments are applied, but the frame moves neither by its length nor by its angle, while :math:`s` advances by its length. The global trajectory (survey plus track) stays continuous, but :math:`s` is no longer the geometric abscissa downstream. E.g. for an :var:`sbend` of 2 m, angle 0.2, :literal:`k1=0.05`, :literal:`e1=0.03` and :literal:`e2=0.02` killed at :math:`s=2` between two quadrupoles, the frame stays at :math:`(x,z,\theta)=(0,2,0)` from the entry to the exit, where :math:`s=4`. The position of a proton of 10 GeV that arrives there at :math:`x=1.07\cdot 10^{-3}`, :math:`y=-1.4\cdot 10^{-4}` moves by :math:`3\cdot 10^{-11}` m through the element, the effect of the pole faces, which are still applied. Without :literal:`kill_body`, the exit is at :math:`(-0.19933, 3.98669, -0.2)`.

**Exactness**
	The maps are exact, with no expansion in the angle, and :math:`\rho(\cos\alpha-1)` is computed as :math:`-2\rho\sin^2(\alpha/2)` without cancellation. The slices compose exactly, hence the number of slices changes the result only by rounding, e.g. by :math:`5\cdot 10^{-14}` m at the exit of an :var:`sbend` of 2 m and angle 0.2 cut into 1000 slices, against one slice.

**Rounding**
	The orientation matrix :math:`W` is not re-orthonormalized along the survey, except for the assemblies. On the beam 1 of the LHC of the example :literal:`ex-lhc`, 13355 rows per turn, :math:`\|W^TW-I\|` is :math:`1.1\cdot 10^{-13}` after one turn and :math:`1.2\cdot 10^{-12}` after 10 turns, i.e. a rounding below :math:`10^{-8}` m on the positions. The sequence closes with :math:`\theta=-2\pi` to the rounding and with a position residual :math:`(x,z)=(2.97\cdot 10^{-5}, -1.42\cdot 10^{-4})` m. This residual comes from the sequence itself: it is :math:`10^4` times the rounding and grows linearly with the number of turns, :math:`(2.970861\cdot 10^{-4}, -1.424074\cdot 10^{-3})` m after 10 turns.

Directions
----------

The lengths of the maps are multiplied by the survey direction :math:`s_{\text{dir}}` and the curvatures by the element direction :math:`e_{\text{dir}}`. The angles of :literal:`xrotation` and :literal:`yrotation` and the angles :literal:`dtheta` and :literal:`dphi` of :literal:`changeref` are multiplied by :math:`e_{\text{dir}}` (and :math:`s_{\text{dir}}`), while the tilt, :literal:`srotation`, the translations (:literal:`translate`, :literal:`dx`, :literal:`dy`, :literal:`dz` of :literal:`changeref`), the angle :literal:`dpsi` of :literal:`changeref` and the misalignments do not depend on :math:`e_{\text{dir}}`, see :ref:`Directions and misalignments <sec.elm.directions>` in the chapter :doc:`Elements <mad_gen_elements>`. The backward survey (:math:`s_{\text{dir}}=-1`) applies the inverse maps in the reverse order. Started from the frame of the last row of a forward survey (:literal:`X0` and :literal:`A0`), it returns to the start, e.g. to :math:`10^{-15}` m on a line of 10 m with tilted bends, a true parallel :var:`rbend`, :literal:`translate`, :literal:`changeref` and rotations. Its rows are those of the forward survey, element by element. The default row of an element (:literal:`atexit`, slice :literal:`-2`) is at its physical exit, which is its entry in the direction of motion, hence its :literal:`l` is :const:`0` and its :literal:`s` decreases from :literal:`s0`. The names of the implicit drifts are generated by each survey and can differ between the two directions, hence the rows must be paired by :literal:`eidx`.

Advanced: module
----------------

The module :literal:`MAD.geomap` provides the maps called by :var:`survey` as :literal:`map(elm, mflw, lw)` with the element, the map flow and the length weight: the body maps :literal:`strex_thick` (straight), :literal:`curex_thick` (curved) and :literal:`curex_thin` (thin bend), the patches :literal:`xrotation`, :literal:`yrotation`, :literal:`srotation`, :literal:`translate`, :literal:`changeref`, :literal:`changedir`, :literal:`changenrj` and :literal:`mistilt` (tilt of the elements), and the misalignments :literal:`misalign`, :literal:`misassment`, :literal:`misassmset` and :literal:`misassmexi` (assemblies).
