.. _ch.prg.elems:

Elements
========

This chapter explains how to add an element to MAD-NG, i.e. an element with its own attributes and its own field, used in the sequences and by :var:`survey`, :var:`track`, :var:`cofind` and :var:`twiss` as the native ones. To define families of magnets sharing their strengths in a lattice, see the :doc:`Guide <mad_gen_guide>` and :ref:`Inheritance <ch.gen.obj>`.

There are three ways, from the simplest to the most complete:

=============================================  ==============================  ===============================
The new element is                             How                             Radiation, knobs, fringe fields
=============================================  ==============================  ===============================
a magnet of multipolar field                   deferred strengths              as the native element
a straight field with its own kick             a scheme of the user            no radiation from the new kick
a thin kick                                    a method :literal:`track`       see the limits below
=============================================  ==============================  ===============================

Deferred Strengths
------------------

A field that is a sum of multipoles needs no new map: a class inherits the maps of a native element, and its strengths are computed from its own attributes by deferred expressions. The following class is an octupole given by its strength :literal:`k`, through the integrated strengths :literal:`knl`:

.. code-block:: mad

    local octupole in MAD.element
    local oct = octupole 'oct' { k=0, knl=\s -> {0, 0, 0, s.k*s.l} }

The new class has all the features of the octupole: method and slices, tilt, misalignments, aperture, radiation and knobs. E.g. positrons of 50 GeV at :math:`x=10^{-2}`, :math:`y=5\cdot 10^{-3}` through :expr:`oct {l=0.5, k=5e4, method=4, nslice=4}` with :literal:`radiate=true` get the same six coordinates as through :expr:`octupole {l=0.5, k3=5e4, method=4, nslice=4}`, i.e. the differences of :math:`p_x` and :math:`p_t` are zero.

A Field with its own Kick
-------------------------

A field that is not a sum of multipoles is given by its kick. The kick is a function :literal:`(elm, m, lw)` applied to the :literal:`m.npar` objects of the map flow :literal:`m`, particles or damaps:

- :literal:`m[i]` is an object with the canonical coordinates :literal:`x`, :literal:`px`, :literal:`y`, :literal:`py`, :literal:`t`, :literal:`pt`, written with operators that work for numbers and TPSA alike, e.g. :expr:`x^3`;
- :literal:`elm` gives the attributes, :literal:`lw` is the length weight of the step, with the sign of the direction of the tracking, hence the kick is proportional to it;
- the strengths are multiplied by the charge of the object, :expr:`(m[i].beam or m.beam).charge`, and by :literal:`m.edir`, the direction of the element in the sequence;
- the kick must be the gradient of a potential to be symplectic.

The kick is composed with the exact drift by a scheme of the module :literal:`MAD.symint`, i.e. the Yoshida schemes :literal:`symint.DKD`. The scheme is stored under a new name, and the class selects this name as its :literal:`method` and inherits :literal:`octupole`, hence its patches, slices, aperture and sub-elements:

.. code-block:: mad

    local sequence, beam, track, symint, dynmap in MAD
    local octupole, quadrupole in MAD.element
    local printf in MAD.utility
    local strex_drift in dynmap

    local function duo_kick (elm, m, lw)        -- here the field of an octupole
      for i=1,m.npar do
        local p = m[i]
        local x, y, b = p.x, p.y, p.beam or m.beam
        local k = b.charge*m.edir*elm.k*elm.l*lw/6
        p.px = p.px - k*(x^3 - 3*x*y^2)
        p.py = p.py + k*(3*x^2*y - y^3)
      end
    end
    symint.DKD.duo = \elm,m,lw -> symint.DKD[4](elm, m, lw, strex_drift, duo_kick)
    local duo = octupole 'duo' { k=0, model='DKD', method='duo' }

    local function line (e)
      return sequence 'line' { l=3, refer='entry',
        quadrupole 'qf' { at=0, l=1, k1=0.2 }, e 'o1' { at=1.5, l=0.5, nslice=2 } }
    end
    local X0 = {x=2e-3, px=1e-4, y=-1e-3, py=2e-4, pt=1e-3}
    local bm = beam { particle='proton', energy=10 }
    local _, a = track { sequence=line(octupole 'oc' {k3=200, method=4}), beam=bm, X0=X0 }
    local _, b = track { sequence=line(duo      'du' {k =200}          ), beam=bm, X0=X0 }
    printf("%.12e %.12e %.12e\n", a[1].px, b[1].px, a[1].px-b[1].px)

The field of this example is the one of an octupole, such that the result can be compared with the native element. The comparison covers forward and backward tracking (:literal:`dir=1` and :literal:`-1`), the two directions of the sequence, a proton and an electron, with and without the compiled maps, for particles and damaps of order 4, with a tilt and with all the misalignments, i.e. 128 cases. The particles are identical, and the largest relative difference of the damaps is :math:`8.7\cdot 10^{-16}`, i.e. rounding. With :math:`k=0` instead, the differences are :math:`1.7\cdot 10^{-6}` for the particles and 1 for the damaps.

The limits of this way are:

- the element must have a length larger than :const:`1e-10` m (:literal:`MAD.constant.minlen`), otherwise the inherited thin lens is used;
- the radiation is computed from the multipoles of the element, hence the field of :literal:`duo_kick` does not radiate;
- the order of the scheme is fixed (the order :const:`4` above), it is not raised by the rules of the :ref:`Minimum order <sec.intrg.minorder>`;
- the kick is written in the script language, hence slower than the compiled maps.

A Thin Kick
-----------

The element of zero length can be written with its own method :literal:`track`, called with the element and the map flow. It calls the actions at the entry and at the exit (the actions of the command, e.g. saving the rows, with the indexes of the slices, exchanged when tracking backward), and the scheme :literal:`thinonly` of :literal:`MAD.symint` for the kick:

.. code-block:: mad

    local symint in MAD
    local thin_element in MAD.element
    local function lens_kick (elm, m, lw)
      for i=1,m.npar do
        local p = m[i]
        local x, y, b = p.x, p.y, p.beam or m.beam
        local k = b.charge*m.edir*elm.kl*lw/6
        p.px = p.px - k*(x^3 - 3*x*y^2)
        p.py = p.py + k*(3*x^2*y - y^3)
      end
    end
    local function lens_track (elm, m)
      local sdir in m
      local ent, exi, i1, i2, i3, i4 = m.atentry, m.atexit, -1, -3, -4, -2
      if sdir < 0 then ent, exi, i1, i2, i3, i4 = exi, ent, i4, i3, i2, i1 end
      m.el, m.lrad = 0, 0
      ent(elm, m,  sdir, i1)
      ent(elm, m,  sdir, i2)
      symint.thinonly(elm, m, sdir, lens_kick)
      exi(elm, m, -sdir, i3)
      exi(elm, m, -sdir, i4)
    end
    local lens = thin_element 'lens' { kind='lens', is_lens=true, kl=0 }
                                                    :set_methods { track=lens_track }

The geometry of :var:`survey` is inherited from :literal:`thin_element`, i.e. a straight step. The tilt, the misalignments and the fringe fields are not applied, since they are part of the native methods. Compared with the native :expr:`multipole {knl={0,0,0,100}}`, over 16 cases (both directions of tracking and of the element, proton and electron, particles and damaps of order 4), the largest relative difference is :math:`2.1\cdot 10^{-16}`.

Adding an Element to the Sources
--------------------------------

An element with a compiled map or a full set of features is added to the sources of MAD-NG in the following files, in this order. The compiled map is optional, a script map is then used:

1. :file:`src/madl_element.mad`: the class with its default attributes, created from :literal:`thick_element`, :literal:`thin_element`, :literal:`drift_element` or :literal:`patch_element`;
2. :file:`src/madl_dynmap.mad`: the script map of the body, the kick or the fringe field, with the same arguments as above;
3. :file:`src/madl_etrck.mad`: the function :literal:`track_xxx` that reads the attributes, chooses the scheme and the maps and calls :literal:`trackelm`, the entry of :literal:`set_methods` at the end, and the entry of the map in the tables :literal:`maps` (:literal:`r` for the particles, :literal:`t` for the damaps, :literal:`p` for the damaps with parameters), which is the script map itself without compiled map;
4. :file:`src/madl_esurv.mad`: the survey of the class, if it is not the one of its parent;
5. :file:`src/mad_dynmap.cpp` (and the declaration in the headers): the compiled map for the three kinds of objects, if any;
6. :file:`tests/utests`: the tests, see :doc:`Tests <mad_prg_tests>`.

Checking a New Element
----------------------

The physics of a new element is checked with a few independent tests, all quick:

- **Symplecticity:** the Jacobian :math:`M` of the map at any orbit satisfies :math:`M^T S M = S` to rounding.
- **Derivatives:** the terms of a damap agree with finite differences of the particles, with a convergence of the steps (:math:`h^2` law, Richardson).
- **Directions and charge:** tracking forward then backward gives the identity, and the results for the two directions of the element and for the two signs of the charge follow the conventions of :ref:`Directions and misalignments <sec.elm.directions>`.
- **Convergence:** the difference to a reference with many slices decreases with the order of the scheme.
- **Limits:** a zero strength, or a known limit, gives the known element.

Generic Elements
----------------

Some fields need no new class. The :var:`genmap` applies a user-defined :doc:`damap <mad_mod_diffmap>` as a thin lens, possibly recomputed at each use by its function :literal:`update`. The descriptor of the damap must be the one of the tracked damaps. The :var:`linmap` is the linear map between two sets of optical functions. The :var:`multipole` is the thin element with the strengths :literal:`knl` and :literal:`ksl`. Their attributes are in :doc:`Elements <mad_gen_elements>`.
