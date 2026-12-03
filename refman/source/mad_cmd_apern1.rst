Aperture n1
===========
.. _ch.cmd.apern1:

The :var:`aper_n1` command computes the aperture margin :math:`n_1`, i.e. the largest primary halo in units of beam size that fits in the aperture, at the slices of the elements with an aperture, as the MAD-X command :literal:`APERTURE` (same halo and pipe polygons, closed orbit tolerance and dispersions).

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
    The *sequence* to analyse. (no default, required).

**beam**
    The reference *beam* providing the geometric emittances :literal:`ex` and :literal:`ey`. (default: the beam of the sequence).

**mtable**
    The *mtable* of a :var:`twiss` command saved at the slices, see :ref:`Aperture margin <sec.apern1.n1>`, otherwise :var:`twiss` is run by the command. The *mtable* must be in derivatives with respect to :math:`p_t` (an error is raised if it was converted by :literal:`dpder`). (default: :const:`nil`).

**interval**
    A *number* specifying the length of the slices [m], i.e. :math:`n_{\text{slice}} = \max(1, \lfloor l/\text{interval}\rfloor)` for each element. (default: :const:`1`).

**halo**
    A *list* specifying the primary halo, the secondary halo, and the horizontal and vertical cuts of the halo polygon [:math:`\sigma`]. (default: :expr:`{6, 8.4, 7.3, 7.3}`).

**cor**
    A *number* specifying the maximum radial uncertainty of the closed orbit [m]. (default: :const:`0.004`).

**bbeat**
    A *number* or a *list* :literal:`{x, y}` specifying the factor of increase of the beam sizes (beta-beating). (default: :const:`1.1`).

**dp**
    A *number* specifying the momentum at the edge of the bucket, in :math:`p_t`. (default: :const:`0.0015`).

**dqf**
    A *number* specifying the peak linear dispersion of the arc [m]. (default: :const:`2.086`).

**betaqfx**
    A *number* specifying the horizontal beta function in the focusing quadrupoles of the arc [m]. (default: :const:`170.25`).

**dparx**, **dpary**
    A *number* specifying the fractional horizontal and vertical parasitic dispersions. (default: :const:`0.273`).

**nco**
    A positive integer specifying the number of azimuths per quadrant of the tolerance racetrack. (default: :const:`5`).

**aperoff**
    A *logical* specifying to use the tilt and the offsets of the apertures, which are ignored by MAD-X. (default: :const:`false`).

**info**
    A *number* specifying the information level. (default: :const:`0`).

The other attributes of :var:`twiss` are passed to the :var:`twiss` command run by :var:`aper_n1`. The command raises the errors of :var:`twiss`, and an error for invalid aperture parameters, negative :literal:`aper_tol`, or :literal:`nco` that is not a positive integer.

Aper_n1 mtable
--------------

The :var:`aper_n1` command returns an *mtable* named and of type :literal:`"n1"` (title from the :var:`twiss` *mtable*) and the :var:`twiss` *mtable*. The *mtable* has one row per slice with an aperture and the columns :literal:`name`, :literal:`kind`, :literal:`s`, :literal:`slc`, :literal:`n1`, :literal:`n1x_m` and :literal:`n1y_m` (:math:`n_1` converted in [m] in :math:`x` and :math:`y` with the beam sizes including :literal:`bbeat`), :literal:`x`, :literal:`y` (the orbit in the unrolled axes), :literal:`beta11`, :literal:`beta22`, :literal:`dx`, :literal:`dy`, :literal:`apertype`, :literal:`aper_1` to :literal:`aper_4`, :literal:`rtol`, :literal:`xtol`, :literal:`ytol`, and the attributes :literal:`n1min`, :literal:`n1name` and :literal:`n1s` (minimum :math:`n_1`, its element and its position [m], not written in the TFS header, :const:`999999`, :literal:`''` and :const:`0` if no slice has an aperture).

.. _sec.apern1.n1:

Aperture margin
---------------

The optics is computed by :var:`twiss` at the slices of the elements given by :literal:`interval`, or given by :literal:`mtable`. To prepare this table separately, the :var:`twiss` command must use :expr:`save='atfull', atsave=aper_n1.atsave, savesel=aper_n1.savesel`, where :literal:`savesel` includes the end of the body of the thin elements and :literal:`atsave` adds the column :literal:`roll` [rad] (zero for an unrolled frame) to keep when writing a TFS file. A table without :literal:`roll` is accepted for the sequences without :literal:`tilt` or :literal:`dpsi`, and raises an error otherwise. The thin elements use their end of body before restoring the frame of the element (the last core row if there is no end row), and the markers use their exit.

The halo, the dispersions and the orbit tolerances use the unrolled transverse axes of the optical functions of :var:`twiss`, the local orbit and pipe being rotated into these axes by :math:`x_u = x\cos(\text{roll}) - y\sin(\text{roll})` and :math:`y_u = x\sin(\text{roll}) + y\cos(\text{roll})`. The halo polygon given by :literal:`halo` is scaled by the beam sizes :math:`\text{bbeat}\sqrt{\epsilon\beta}`, shifted by the orbit, the design dispersion :math:`D\cdot dp` (both signs), the parasitic dispersion :math:`\text{bbeat}\;\text{dpar}\sqrt{\beta/\text{betaqfx}}\;\text{dqf}\,(|p_t|+dp)` plus the beating of the design dispersion :math:`(\text{bbeat}-1)|D\cdot dp|`, and the tolerances, i.e. the radial uncertainty :literal:`cor` of the orbit and the attribute :literal:`aper_tol` :literal:`{r, x, y}` of the elements, combined in a racetrack sampled by :literal:`nco` azimuths per quadrant.

The pipe polygon comes from the :literal:`apertype` and the :literal:`aperture` of the elements (kinds :literal:`circle`, :literal:`ellipse`, :literal:`rectangle`, :literal:`rectcircle`, :literal:`rectellipse`, :literal:`racetrack` and :literal:`octagon` as MAD-X, and :literal:`square` and :literal:`polygon`, the other kinds being skipped), with its tilt and offsets when :literal:`aperoff=true`, while the rotations of the frames of the elements are always taken into account.

Examples
--------

The following example computes :math:`n_1` along a FODO cell, then from a :var:`twiss` *mtable* computed separately:

.. code-block:: mad

    local sequence, beam, aper_n1 in MAD
    local quadrupole in MAD.element
    local printf in MAD.utility
    local seq = sequence 'fodo' { l=10, refer='entry',
      quadrupole 'qf' { at=0, l=1, k1= 0.3, aperture={kind='circle', 0.02} },
      quadrupole 'qd' { at=5, l=1, k1=-0.3, aperture={kind='circle', 0.02} },
    }
    seq.beam = beam { particle='proton', energy=450, exn=3.75e-6, eyn=3.75e-6 }
    local tbl = aper_n1 { sequence=seq, interval=0.5 }
    printf("%d %s %.4f\n", #tbl, tbl.n1name, tbl.n1min)  -- e.g. 6 qf 31.6071

    local twiss in MAD
    local tws = twiss { sequence=seq, nslice=2, save='atfull',
                        atsave=aper_n1.atsave,
                        savesel=aper_n1.savesel }
    local again = aper_n1 { sequence=seq, mtable=tws }
    printf("%.4f\n", again.n1min)                     -- 31.6071

Both quadrupoles give the same minimum to the printed precision. The reported element can be either :literal:`qf` or :literal:`qd`.

Verified properties
-------------------

Without tolerances and dispersions (:literal:`cor=0`, :literal:`bbeat=1`, :literal:`dp=0`, :literal:`dparx=dpary=0`), the halo polygon is made of 10 apexes per quadrant on the secondary halo (:math:`8.4\sigma`) between the cuts (:math:`7.3\sigma`), at the angles :math:`a_k` from :math:`\arccos(7.3/8.4)` to :math:`\pi/2-\arccos(7.3/8.4)`. Hence for a circular pipe of radius :math:`R`,

.. math::

   n_1 = 6R/\max_k\sqrt{(8.4\cos a_k\,\sigma_x)^2 + (8.4\sin a_k\,\sigma_y)^2},

with an analogous closed form for an elliptic pipe. On the FODO cell of the example above, :var:`aper_n1` agrees with these closed forms to :math:`4.8\cdot 10^{-4}` (circle of 2 cm) and :math:`8.5\cdot 10^{-4}` (ellipse of 3 cm by 1.5 cm). The deviation is the approximation of the pipe by a polygon, as in MAD-X: up to 19 apexes per quadrant, i.e. at most :math:`1-\cos(\pi/76) = 8.5\cdot 10^{-4}` between two apexes.
