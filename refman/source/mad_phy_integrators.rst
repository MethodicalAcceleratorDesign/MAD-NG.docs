Integrators
===========
.. _ch.phy.intrg:

The symplectic integrators of the thick elements and the selectors of the slices.

symint
------

Symplectic integrators and slices selectors.

.. code-block:: lua

    track { ..., method=4, model='TKT', nslice=n }   -- order, model, slices
    track { ..., nslice={0.1, 0.4, 0.4, 0.1} }        -- weights of the slices
    track { ..., save='atbody' }                      -- save at selected slices
    local atmid, atbody in MAD.symint.slcsel          -- slices selectors

The module symint provides the catalog of symplectic integrators from 1st to
8th order used by track and survey, and the selectors of the slices used by
the actions and the save and aper attributes of the commands.

- Integrators are called as integrate(elm, mflw, elw, thick, kick) with the
  maps thick and kick of dynmap called as map(elm, mflw, slw, stp) for each
  integration step, and the action mflw.atslice called after each slice.
- The schemes by order (method 1..8) are the Yoshida schemes DKD (2, 4, 6,
  8) for the models DKD and TKT, and the schemes KMK (2..12, Boole's rule)
  used by the electrostatic septa and the generic maps; named schemes are simple, collim, teapot2, teapot3 and
  teapot4 (e.g. method='teapot2').
- nslice (of the element or of the command) is a positive integer, a list of
  length weights, or a generator returning the weights slc(elm, mflw, elw).
- The slices indexes islc are: -1 entry, -3 begin, 0..nsl slices, -4 end,
  -2 exit. The selectors in slcsel are predicates sel(elm, mflw, lw, islc):
  atentry, atbegin, atfirst, atmid, atlast, atend, atexit (single),
  atenbeex, atentex, atpatch, atslice, atslicel, atslicer, atcore,
  atbody, atborder (multiple), atfront, atback, atfull, atstd, atstd1,
  atbound, atsample (composed), atall, atnone.
- actionat(act, sel) and action(act) build actions calling mflw[act] at the
  selected slices, redo and noredo select the slices repeated (radiation).

.. rubric:: Return values

The module symint with the schemes DKD, TKT, KMK, thinonly, driftonly,
thickonly, the selectors slcsel, their bits slcbit and getslcbit, and the
helpers get_slicing, actionat, action, redo, noredo.

.. rubric:: Examples

.. code-block:: lua

    local sequence, beam, track in MAD
    local quadrupole in MAD.element
    local atmid in MAD.symint.slcsel
    local seq = sequence 'line' { l=3, refer='entry',
      quadrupole 'q' { at=0, l=1, k1=0.5 } }
    seq.beam = beam { particle='proton', energy=1 }
    local t = track { sequence=seq, X0={x=1e-3}, nslice=4, save='atslice',
                      observe=0 }                 -- observe all elements
    print(t[1].name, t[1].slc, t[3].slc, t.s[3])  -- q 0 2 0.5
    local t = track { sequence=seq, X0={x=1e-3}, nslice=3, savesel=atmid,
                      observe=0 }
    print(#t, t[1].slc, t.s[1])                   -- 2 2 0.66666666666667
                                       -- (q and the next implicit drift)

symint selectors
~~~~~~~~~~~~~~~~

Selectors of the slices (save, aper, actions).

An element is tracked by steps identified by the slice index islc: -1 entry
(before the misalignment and the tilt), -3 begin (after them), 0, 1, ...,
nsl slices of the body (0 before the first step), -4 end (before the inverse
tilt and misalignment), -2 exit. The selectors of MAD.symint.slcsel are
predicates sel(elm, mflw, lw, islc) selecting:

::

      atentry  -1         atbegin  -3         atend    -4         atexit   -2
      atfirst  0          atmid    ceil(nsl/2) atlast  nsl
      atenbeex <0 (entry, begin, end, exit)   atentex  -1, -2
      atpatch  -3, -4                         atslice  0..nsl
      atslicel 1..nsl     atslicer 0..nsl-1   atcore   1..nsl-1
      atbody   1..nsl-1 (or the single slice of nsl=1)
      atborder 0, nsl     atfront  -1, -3     atback   -2, -4
      atfull   0..nsl, -2 (slices and exit)   atstd    1..nsl-1, -2
      atstd1   atbody, -2                     atbound  <=0, nsl
      atsample <=0, ceil(nsl/2), nsl          atall    all       atnone none

save, aper and the actions (atentry, atslice, atexit, ...) of the commands
accept these names, e.g. save='atbody' saves the inner slices of the
elements, aper='atfull' checks the aperture at all slices and at the exit.

