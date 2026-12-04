Aperture
========
.. _ch.phy.aper:

The :doc:`track <mad_cmd_track>` command checks the transverse position of the particles and of the orbit part of the damaps against the aperture of the elements, see :ref:`Aperture <sec.elm.aper>` in the chapter :doc:`Elements <mad_gen_elements>` for the shapes, the tilt and the offsets of the apertures. The command :doc:`aper_n1 <mad_cmd_apern1>` computes the aperture in units of beam size :math:`n_1`.

Aperture checks
---------------

The checks are controlled by the attributes of :var:`track` (also used by :var:`cofind` and :var:`twiss`):

**aper**
	A *logical* or the name of a slice selector specifying where the aperture is checked. The value :const:`true` checks at the end of the body of the elements (index :literal:`-4`, in the frame of the element) and at the exit of the markers, see :ref:`Slice selectors <sec.track.slcsel>`. (default: :const:`true`).

**apersel**
	A *callable* :literal:`(elm, mflw, lw, islc)` selecting the slices where the aperture is checked, with precedence over :literal:`aper`. It is also called once without element (:literal:`elm=nil`) to determine the slices to consider, hence it must handle :literal:`elm=nil`. (default: :const:`nil`).

**aperture**
	A *mappable* specifying the default aperture used for the elements without aperture. (default: the :literal:`aperture` of the sequence, otherwise :expr:`{kind='circle', 1}`).

**ataper**
	A *callable* :literal:`(elm, mflw, lw, islc)` called after each aperture check. (default: :const:`nil`).

The kind of the aperture of an element comes from its attribute :literal:`apertype` (MAD-X), which defaults to the :literal:`kind` of its :literal:`aperture`, itself defaulting to :literal:`'circle'`. A :literal:`circle` of radius :const:`0` is undefined as in MAD-X and the default aperture of the command is used instead, and the half widths that are zero or missing do not limit the aperture (the extents 1 of :literal:`square`, 1 and 2 of :literal:`rectangle`, :literal:`ellipse`, :literal:`racetrack` and :literal:`octagon`, 1 to 3 of :literal:`rectcircle` and 1 to 4 of :literal:`rectellipse`). The positions on the boundary are inside.

Lost particles
--------------

A particle or a damap outside the aperture gets the status :literal:`"lost"`, its :literal:`spos` and :literal:`turn` record the position and the turn of the loss, and it is removed from the tracking: the tracked objects are :literal:`mflw[1..npar]` and the lost ones are moved to :literal:`mflw[npar+1..tpar]`, where :literal:`tpar` is the initial number of objects, each keeping its :literal:`id` and its coordinates at the loss. A lost object exchanges its place with the last tracked one, i.e. the indexes of the tracked objects change and their :literal:`id` identifies them. The :var:`track` command saves one row with the status :literal:`"lost"` at the position of the loss (with the slice index of the check), then no more row for this object, and the header attribute :literal:`lost` of the *mtable* counts the losses. With :literal:`info>=1`, the losses are printed with the coordinates of the lost objects.

Examples
--------

The following example tracks four particles through two apertures, three are lost:

.. code-block:: mad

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

The following example shows the information kept for a lost particle:

.. code-block:: mad

    local sequence, beam, track in MAD
    local marker in MAD.element
    local seq = sequence 'line' { l=10, refer='entry',
      marker 'm1' { at=2, aperture={kind='rectangle', 0.02, 0.01} },
    }
    seq.beam = beam { particle='proton', energy=450 }
    local mtbl, mflw = track { sequence=seq, X0={ {x=0.019}, {x=0.021} } }
    print(mtbl.lost, mflw.npar, mflw.tpar)          -- 1 1 2
    print(mflw[2].id, mflw[2].status, mflw[2].x)    -- 2 lost 0.021
    local r = mtbl[#mtbl-1]                         -- row of the loss
    print(r.name, r.s, r.id, r.status, r.turn)      -- m1 2 2 lost 1

Verified properties
-------------------

The checks were compared with predicates written independently from the definitions of the shapes in :ref:`Aperture <sec.elm.aper>`, for 4000 random positions per case:

- **Shapes:** :literal:`square`, :literal:`rectangle`, :literal:`circle`, :literal:`ellipse`, :literal:`rectcircle`, :literal:`rectellipse`, :literal:`racetrack` and :literal:`octagon` give the same lost particles as the predicates. This holds without tilt and offsets, and with :literal:`tilt=0.3`, :literal:`xoff=2e-3`, :literal:`yoff=-1e-3` applied as in the formula of :math:`(x_a, y_a)`.
- **Boundary:** the positions on the boundary are inside, e.g. the corner :math:`(0.02, 0.01)` of a rectangle is kept and :math:`x = 0.02+10^{-15}` is lost.
- **Polygon:** the inside of a polygon is given by a nonzero winding number. For a convex hexagon it agrees with the even-odd rule. For a pentagram it agrees with the nonzero winding rule and not with the even-odd rule, i.e. its centre is inside.
- **Octagon of MAD-X:** the conversion of the MAD-X parameters :math:`(w, h, a_1, a_2)` (angles of the vertices :math:`(w, w\tan a_1)` and :math:`(h/\tan a_2, h)`) gives the MAD-NG lengths :math:`l_1 = w - h\tan(\pi/2 - a_2)` and :math:`l_2 = h - w\tan a_1` of the same cut.
- **Slices checked:** the aperture is checked only at the selected slices. A proton entering a quadrupole of :math:`k_1=1` and length :math:`\pi` (phase advance :math:`\pi`) on axis with :math:`p_x=0.012` reaches :math:`|x|=0.012` in the middle of the body and returns near the axis at its end: with a circle of radius :const:`0.01` and 8 slices, it is kept with the default :literal:`aper=true` (end of the body), and lost at the first slice outside, :math:`s=3\pi/8` (:math:`x \approx 0.012\sin(3\pi/8) = 0.01109`), with :literal:`aper='atslice'`. The losses inside long elements need the selectors of the slices and enough slices.
- **Frame of the element:** the aperture is checked in the frame of the element, i.e. it follows its misalignments and its tilt. For a circle of radius :const:`0.01` displaced by :literal:`dx=1e-3` (:literal:`misalign=true`), the particles at :math:`x=0.0105` and :math:`-0.0088` are kept and those at :math:`-0.0095` and :math:`0.0112` are lost, i.e. :math:`x-dx` is checked. For a flat rectangle :math:`0.02\times 0.005` in an element of :literal:`tilt` :math:`=\pi/2`, the particle at :math:`x=0.01` is lost and the one at :math:`y=0.01` is kept.

Advanced: module
----------------

The module :literal:`MAD.aperture` provides the check functions of the shapes :literal:`square`, :literal:`rectangle`, :literal:`circle`, :literal:`ellipse`, :literal:`rectcircle`, :literal:`rectellipse`, :literal:`racetrack`, :literal:`octagon`, :literal:`polygon` and :literal:`bbox`, called as :literal:`check(elm, mflw, aperture, islc)`, and :literal:`apercheck(elm, mflw, lw, islc)`, the action of :var:`track` checking the aperture of the element (or the default aperture). An unknown kind of aperture and :literal:`polygon` vertices of different sizes trigger an error.
