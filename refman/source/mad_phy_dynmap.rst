Dynamic Maps
============
.. _ch.phy.dynmap:

The maps of the elements used by the tracking of the particles and the damaps.

dynmap
------

Dynamic maps of the elements for track.

.. code-block:: lua

    local fringe in MAD.dynmap          -- fringe fields flags
    elm { ..., fringe=fringe.mult }     -- enable multipolar fringe fields
    map(elm, mflw, lw [, islc])         -- calling convention of the maps

The module dynmap provides the catalog of the dynamic maps used by track to
integrate the particles and damaps through the elements, mainly from the
work of E. Forest (PTC/FPP) [Forest98, Forest02, Forest06].

- Maps are called by the integrators of symint as map(elm, mflw, lw) with
  the element, the map flow and the length weight of the slice.
- Drifts and kicks: strex_drift, strex_kick, strex_kickhs (straight exact),
  curex_drift, curex_kick (curved exact), sbend_thick, sbend_kick,
  rbend_thick, rbend_kick, quad_thick, quad_kick, quad_thicks, quad_kicks,
  quad_thickh, quad_kickh, solen_thick, esept_thick, esept_kick, rfcav_kick,
  rfcav_kickn, acdip_kick, acquad_kick, wire_kick, bbeam_kick, bbeam_kick6D,
  nllens_kick, linm_thin, genm_thick.
- Patches: xrotation, yrotation, srotation, tilt, translate, changeref,
  changedir, changenrj, misalign, asmframe.
- Fringe fields: strex_fringe, curex_fringe, solen_fringe, rfcav_fringe,
  dipeg_fringe, enabled by the flags of the elements attribute fringe:
  none, bend (bending), mult (multipolar), qsad (multipolar with quad
  SAD), rfcav (rfcavity), solen (solenoid), comb (bend+mult), combqs
  (bend+qsad).
  The attribute fringe of track (true: elements flags, false: none, or
  flags) and frngmax (maximum multipole order) control them globally.
- Fields: bxby(nmul, knl, ksl, x, y) and bxbyh (curved multipoles) return
  the transverse fields of the multipoles.
- The model of track ('DKD' or 'TKT') selects the thick maps (drift-kick-drift
  or thick-kick-thick).

.. rubric:: Return values

The module dynmap with the maps and the fringe fields flags.

.. rubric:: Examples

.. code-block:: lua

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

