Aperture n1
===========
.. _ch.cmd.apern1:

The :var:`aper_n1` command is used to compute the aperture margin n1 as the MAD-X command APERTURE.

Command synopsis
----------------

.. code-block:: lua
    :caption: Synopsis of the :var:`aper_n1` command with default setup.
    :name: fig-apern1-synop

    local mtbl, tws = aper_n1 {
      sequence=seq,     -- sequence (required)
      beam=nil,         -- beam (default sequence.beam, emittances ex, ey used)
      mtable=nil,       -- twiss mtable saved at the slices (save='atfull')
      interval=1,       -- slice length [m], nslice = max(1, floor(l/interval))
      halo={6, 8.4, 7.3, 7.3}, -- primary, secondary halo, h and v cuts [sigma]
      cor=0.004,        -- maximum radial closed orbit uncertainty [m]
      bbeat=1.1,        -- beam size increase (number or {x, y})
      dp=0.0015,        -- bucket edge in pt
      dqf=2.086,        -- peak linear dispersion of the arc [m]
      betaqfx=170.25,   -- beta x in the arc focusing quadrupoles [m]
      dparx=0.273,      -- fractional horizontal parasitic dispersion
      dpary=0.273,      -- fractional vertical parasitic dispersion
      nco=5,            -- azimuths per quadrant (positive integer)
      aperoff=false,    -- use aperture tilt and offsets (ignored by MAD-X)
      info=0,           -- information level (output on terminal)
      -- the other attributes of twiss with the same meaning
    }

The :var:`aper_n1` command supports the following attributes:

**sequence**
    Sequence. (no default, required).

**beam**
    Beam (default sequence.beam, emittances ex, ey used). (default: :literal:`nil`).

**mtable**
    Twiss mtable saved at the slices (save='atfull'). (default: :literal:`nil`).

**interval**
    Slice length [m], nslice = max(1, floor(l/interval)). (default: :literal:`1`).

**halo**
    Primary, secondary halo, h and v cuts [sigma]. (default: :literal:`{6, 8.4, 7.3, 7.3}`).

**cor**
    Maximum radial closed orbit uncertainty [m]. (default: :literal:`0.004`).

**bbeat**
    Beam size increase (number or {x, y}). (default: :literal:`1.1`).

**dp**
    Bucket edge in pt. (default: :literal:`0.0015`).

**dqf**
    Peak linear dispersion of the arc [m]. (default: :literal:`2.086`).

**betaqfx**
    Beta x in the arc focusing quadrupoles [m]. (default: :literal:`170.25`).

**dparx**
    Fractional horizontal parasitic dispersion. (default: :literal:`0.273`).

**dpary**
    Fractional vertical parasitic dispersion. (default: :literal:`0.273`).

**nco**
    Azimuths per quadrant (positive integer). (default: :literal:`5`).

**aperoff**
    Use aperture tilt and offsets (ignored by MAD-X). (default: :literal:`false`).

**info**
    Information level (output on terminal). (default: :literal:`0`).

Description
-----------

The command aper_n1 computes the aperture margin n1, i.e. the largest
primary halo [sigma] fitting in the aperture, as the MAD-X command
APERTURE (same halo and pipe polygons, closed orbit tolerance and
dispersions), at the slices of the elements with an aperture. Thin elements
use their physical ending point before restoring the element frame
(the last core row if no ending row is supplied); markers use the exit.

- The optics is computed by twiss at the slices of the elements (interval),
  or given by mtable. To prepare that table separately, use
  twiss { ..., save='atfull', atsave=aper_n1:var_get'atsave',
  savesel=aper_n1:var_get'savesel' }
  savesel includes the ending point of thin elements; atsave adds roll
  [rad], zero for an unrolled frame. Keep that column
  when writing a TFS file. Tables without roll are accepted for
  sequences without tilt or dpsi.
- The halo, dispersions and orbit tolerances use the unrolled transverse
  axes of the Twiss optical functions. The local orbit and pipe are
  rotated into those axes using roll: x_u=cos(roll)\*x-sin(roll)\*y and
  y_u=sin(roll)\*x+cos(roll)\*y. A missing roll column means zero.
  The halo construction remains the
  MAD-X model in the two transverse planes.
- The halo polygon (halo) is scaled by the beam sizes bbeat\*sqrt(e\*beta),
  shifted by the orbit, the design dispersion (dx\*dp, both signs), the
  parasitic dispersion dpar\*sqrt(beta/betaqfx)\*dqf\*(\|pt\|+dp) and the
  tolerances: the radial orbit uncertainty cor and the aper_tol {r, x, y}
  of the elements (racetrack, nco azimuths per quadrant).
- The pipe polygon comes from apertype and aperture (kinds circle, ellipse,
  rectangle, rectcircle, rectellipse, racetrack, octagon, as MAD-X), with
  its aperture tilt and offsets when aperoff=true. Element frame rotations
  are accounted for regardless of aperoff.

Return values
-------------

The mtable named and of type 'n1' (title from the twiss mtable) with one row per slice and the columns:
name, kind, s, slc, n1, n1x_m, n1y_m (n1 in m in x and y), x, y, beta11,
beta22, dx, dy, apertype, aper_1..aper_4, rtol, xtol, ytol,
the attributes n1min, n1name and n1s (minimum n1, its element and
position [m], not written in the TFS header; 999999, '' and 0 if no slice has an aperture),
and the twiss mtable.

Raised errors
-------------

aper_n1 triggers the errors of twiss, and an error for invalid aperture
parameters, negative aper_tol, or nco that is not a positive integer. A
supplied table of a rotated sequence must contain roll (use
atsave=aper_n1:var_get'atsave' when computing twiss).

Examples
--------

.. code-block:: lua

    local sequence, beam, aper_n1 in MAD
    local quadrupole in MAD.element
    local printf in MAD.utility
    local seq = sequence 'fodo' { l=10, refer='entry',
      quadrupole 'qf' { at=0, l=1, k1= 0.3, aperture={kind='circle', 0.02} },
      quadrupole 'qd' { at=5, l=1, k1=-0.3, aperture={kind='circle', 0.02} },
    }
    seq.beam = beam { particle='proton', energy=450, exn=3.75e-6, eyn=3.75e-6 }
    local tbl = aper_n1 { sequence=seq, interval=0.5 }
    printf("%d %s %.4f\n", #tbl, tbl.n1name, tbl.n1min)  -- 6 qd 31.6071

    local twiss in MAD
    local tws = twiss { sequence=seq, nslice=2, save='atfull',
                        atsave=aper_n1:var_get'atsave',
                        savesel=aper_n1:var_get'savesel' }
    local again = aper_n1 { sequence=seq, mtable=tws }
    printf("%.4f\n", again.n1min)                     -- 31.6071

