Aperture
========
.. _ch.phy.aper:

The aperture of the elements and the loss of the particles, see also the command :doc:`aper_n1 <mad_cmd_apern1>`.

aperture
--------

Aperture models checked during tracking.

.. code-block:: lua

    elm { aperture={kind='circle', r} }               -- element aperture
    elm { aperture={kind='rectangle', a, b, tilt=ang, xoff=dx, yoff=dy} }
    elm { aperture={kind='polygon', vx={...}, vy={...}, maper={...}} }
    elm { aperture=r, apertype='circle' }             -- MAD-X style
    track { ..., aperture={kind='circle', 1}, aper=true }  -- default aperture
    local apercheck in MAD.aperture                   -- check function

The module aperture provides the aperture models used by track (aper=true)
to check the transverse positions of the particles and damaps (orbit part).
The positions on the boundaries are inside, particles outside get the status
'lost' and are removed from the tracking.

- The kinds of aperture and their parameters {a1, a2, a3, a4} are:
  square      a1 half side,
  rectangle   a1, a2 half sides,
  circle      a1 radius,
  ellipse     a1, a2 half axes,
  rectcircle  rectangle a1, a2 and circle a3,
  rectellipse rectangle a1, a2 and ellipse a3, a4,
  racetrack   rectangle a1, a2 with corners of radii a3, a4,
  octagon     rectangle a1, a2 with corners cut by a3 (x), a4 (y),
  polygon     vertices vx, vy (closed), maper optional inner aperture
  (shortcut),
  bbox        \|x\| <= a1, \|px\| <= a2, \|y\| <= a3, \|py\| <= a4.
- The kind comes from apertype, or from aperture.kind (default 'circle').
- The position in the aperture frame removes first the offsets xoff, yoff
  (or aper_offset), then rotates by -tilt (or -aper_tilt), as SixTrack.
- As MAD-X, zero or missing extents do not limit, a circle of radius 0 is
  undefined and replaced by the default aperture of track.
- By default, track checks the apertures at the end of the elements and at
  the exit of markers (aper=true), info >= 1 prints the lost particles.

.. rubric:: Return values

The module aperture with the check functions square, rectangle, circle,
ellipse, rectcircle, rectellipse, racetrack, octagon, polygon and bbox,
called as check(elm, mflw, aperture, islc), and apercheck(elm, mflw, lw, islc)
the action of track checking the aperture of the element (or the default).

.. rubric:: Raised errors

The check triggers an error for an unknown kind of aperture, or for polygon
vertices of different sizes.

.. rubric:: Examples

.. code-block:: lua

    local sequence, beam, track in MAD
    local marker in MAD.element
    local seq = sequence 'line' { l=10, refer='entry',
      marker 'm1' { at=2, aperture={kind='rectangle', 0.02, 0.01} },
      marker 'm2' { at=6, aperture={kind='circle', 0.015, xoff=0.01} },
    }
    seq.beam = beam { particle='proton', energy=450 }
    local X0 = { {x=0.019}, {x=0.021}, {y=0.012}, {x=-0.006} }
    local mtbl, mflw = track { sequence=seq, X0=X0 }
    print(mtbl.lost, mflw.npar, mflw[1].id)          -- 3 1 1

aperture lost
~~~~~~~~~~~~~

Particles lost on the aperture.

A particle (or damap) outside the aperture gets the status 'lost' and is
moved at the end of the map flow: the tracked objects are mflw[1..npar]
and the lost ones mflw[npar+1..tpar] (tpar is the initial number), each
with its id, its coordinates at the loss and its status. track saves one
row with the status 'lost' at the loss (name, s, slc, turn and coordinates
of the particle), then no more row for this particle, and the header
attribute lost of the mtable counts the losses. info >= 1 prints the losses.

.. rubric:: Examples

.. code-block:: lua

    local sequence, beam, track in MAD
    local marker in MAD.element
    local seq = sequence 'line' { l=10, refer='entry',
      marker 'm1' { at=2, aperture={kind='rectangle', 0.02, 0.01} },
    }
    seq.beam = beam { particle='proton', energy=450 }
    local mtbl, mflw = track { sequence=seq, X0={ {x=0.019}, {x=0.021} } }
    print(mtbl.lost, mflw.npar, mflw.tpar)          -- 1 1 2
    print(mflw[2].id, mflw[2].status, mflw[2].x)    -- 2 lost 0.021
    local r = mtbl[#mtbl-1]                           -- row of the loss
    print(r.name, r.s, r.id, r.status, r.turn)        -- m1 2 2 lost 1

