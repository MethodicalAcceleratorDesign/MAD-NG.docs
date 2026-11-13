Geometric Maps
==============
.. _ch.phy.geomap:

The maps of the elements used by the survey.

geomap
------

Geometric maps of the elements for survey.

.. code-block:: lua

    map(elm, mflw, lw)                  -- calling convention of the maps

The module geomap provides the catalog of the geometric 3D maps used by survey
to move the global position V and orientation matrix W of the reference frame
through the elements.

- Maps are called as map(elm, mflw, lw) with the element, the map flow (sdir,
  tdir, edir, el, ang, tlt, V, W) and the length weight of the slice.
- Body maps: strex_thick (straight), curex_thick (curved), curex_thin (thin
  bend, e.g. multipole with angle).
- Patches: xrotation, yrotation, srotation (angle), translate (dx, dy, dz),
  changeref (dx, dy, dz, dtheta, dphi, dpsi), changedir, changenrj, and
  mistilt (rotation by the tilt of the elements).
- Misalignments: misalign (dx, dy, dz, dtheta, dphi, dpsi of the elements),
  misassment, misassmset, misassmexi (assemblies).
- Directions: lengths depend on sdir (survey dir), curvatures on edir
  (sequence dir), angles on tdir = edir x sdir; misalignments and the x-y
  quantities (tilt, srotation, translate) do not depend on edir (as MAD-X
  bv=-1), xrotation, yrotation, changeref dphi and dtheta do.

.. rubric:: Return values

The module geomap with the maps.

.. rubric:: Examples

.. code-block:: lua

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

