Errors
======
.. _ch.cmd.errors:

The :var:`errors` command is used to assign, load, clear or save field and alignment errors.

Command synopsis
----------------

.. code-block:: lua
    :caption: Synopsis of the :var:`errors` command with default setup.
    :name: fig-errors-synop

    local mtbl = errors {
      sequence=seq,     -- sequence (required)
      range=nil,        -- range of the sequence (or of the table)
      select=nil,       -- selector of the elements (see sequence:foreach)
      clear=false,      -- clear all errors first
      table=false,      -- mtable (or file name) of errors to load
      align=false,      -- alignment errors {dx, dy, dz, dphi, dtheta, dpsi}
      fcomp=false,      -- field errors {dknl={...}, dksl={...}}
      mrerr=false,      -- monitor read errors {mredx, mredy, mresx, mresy}
      fadd=false,       -- add field errors to the existing ones (or replace)
      save=false,       -- save the errors in a mtable (or file name)
      compact=false,    -- do not save the elements without errors
      info=nil,         -- information level (output on terminal)
      debug=nil,        -- debugging information level (output on terminal)
    }

The :var:`errors` command supports the following attributes:

**sequence**
    Sequence. (no default, required).

**range**
    Range of the sequence (or of the table). (default: :literal:`nil`).

**select**
    Selector of the elements (see sequence:foreach). (default: :literal:`nil`).

**clear**
    Clear all errors first. (default: :literal:`false`).

**table**
    Mtable (or file name) of errors to load. (default: :literal:`false`).

**align**
    Alignment errors {dx, dy, dz [m], dphi, dtheta, dpsi [rad]}, see Misalignments below. (default: :literal:`false`).

**fcomp**
    Field errors {dknl={...}, dksl={...}}. (default: :literal:`false`).

**mrerr**
    Monitor read errors {mredx, mredy [m] (offsets), mresx, mresy [1] (relative scalings)}. (default: :literal:`false`).

**fadd**
    Add field errors to the existing ones (or replace). (default: :literal:`false`).

**save**
    Save the errors in a mtable (or file name). (default: :literal:`false`).

**compact**
    Do not save the elements without errors. (default: :literal:`false`).

**info**
    Information level (output on terminal). (default: :literal:`nil`).

**debug**
    Debugging information level (output on terminal). (default: :literal:`nil`).

Description
-----------

The command errors manages the errors of the elements of a sequence, in the
order: clear, load from table, assign align, fcomp and mrerr, then save.

- align, fcomp and mrerr are assigned to the selected elements (range and
  select as sequence:foreach), elements with names starting by '$' are
  skipped. Field errors are always used by the tracking, alignment errors
  only with misalign=true in survey, track, twiss.
- The details are in the subtopics misalignments, field, random and table.

Return values
-------------

The mtable of errors if save is set (nil otherwise), with the columns:
name, k0l, k0sl, ..., k20l, k20sl, dx, dy, ds, dphi, dtheta, dpsi, mredx,
mredy, mresx, mresy, and the generated column ename.

Raised errors
-------------

errors triggers an error if the sequence is missing or invalid, if fcomp does
not return a table, or if the table of errors has no column name.

Examples
--------

.. code-block:: lua

    local sequence, errors in MAD
    local quadrupole in MAD.element
    local seq = sequence 'fodo' { l=10, refer='entry',
      quadrupole 'qf' { at=0, l=1, k1= 0.3 },
      quadrupole 'qd' { at=5, l=1, k1=-0.3 },
    }
    errors { sequence=seq, select={pattern='^q'}, fcomp={dknl={0, 1e-4}},
             align={dx=1e-4} }
    local tbl = errors { sequence=seq, save=true, compact=true }
    print(#tbl, tbl[1].name, tbl[1].k1l, tbl[1].dx)   -- 2 qf 0.0001 0.0001
    errors { sequence=seq, clear=true }
    print(seq:ealign(seq.qf))                         -- nil

Field
-----

Field errors of the multipoles.

fcomp={dknl={...}, dksl={...}} sets the integrated normal and skew
multipole errors of the thick and thin elements (dknl[1] is the dipole
error, dknl[2] the quadrupole error [1/m], ...), added to the strengths of
the elements by the maps. fadd=true adds them to the existing errors
instead of replacing them. mrerr={mredx=..., mredy=..., mresx=...,
mresy=...} sets the read errors of the monitors (attribute merr), used by
correct with monerr.

Misalignments
-------------

Alignment errors and permanent misalignments.

The misalignments of an element are the translations dx, dy, dz [m] and the
rotations dtheta (around y), dphi (around x), dpsi (around s) [rad] of the
element frame, applied at its entry, as in MAD-X EALIGN (ds is the MAD-X
name of dz and is ignored with a warning). Two kinds are combined:

- errors (sequence:misalign(mis, ...) or errors {align=...}), read by
  sequence:ealign(elm), used only with misalign=true in the commands.
- permanent placements (sequence:misalign('place', mis, ...), read by
  sequence:align(elm), or the attribute misalign of the element), always
  used.

Alignment errors belong to each sequence occurrence, even when the same
element object is reused. Field and monitor errors are element attributes
and are shared with that object; use sequence:unique() for independent
element errors. Sub-elements have no sequence alignment-error slot; their
permanent placement uses the element's misalign attribute.

The survey with misalign=true gives the positions of the misaligned
elements, track gives the orbit of the misaligned lattice.

Random
------

Random and element dependent errors.

align, fcomp and mrerr can contain deferred expressions, evaluated for each
element, or be functions called with the element and returning the table,
e.g. align={dx:=1e-4\*randn()} gives a different random dx to each element,
fcomp=\\e -> {dknl={0, 1e-3\*e.k1}} a relative quadrupole error. Use
randseed or a dedicated generator (see gmath random) for reproducible
errors, randtn for truncated gaussian distributions.

.. code-block:: mad

    local sequence, errors in MAD
    local quadrupole in MAD.element
    local randn, randseed in MAD.gmath
    local seq = sequence 'fodo' { l=10, refer='entry',
      quadrupole 'qf' { at=0, l=1, k1= 0.3 },
      quadrupole 'qd' { at=5, l=1, k1=-0.3 },
    }
    randseed(1)
    errors { sequence=seq, select={pattern='^q'}, align={dx:=1e-4*randn()},
             fcomp=\e -> {dknl={0, 1e-3*e.k1}} }
    print(seq:ealign(seq.qf).dx ~= seq:ealign(seq.qd).dx) -- true
    print(seq.qf.dknl[2], seq.qd.dknl[2])                 -- 0.0003 -0.0003

Table
-----

Tables of errors.

table loads the errors of an mtable or a TFS file (e.g. from MAD-X ESAVE)
with a column name and the columns k0l..k20l, k0sl..k20sl, dx, dy, ds (or
dz), dphi, dtheta, dpsi, mredx, mredy, mresx, mresy (or the MAD-X names
mrex, mrey, mscalx, mscaly), the column names are not case sensitive.
If both ds and dz are present, dz takes precedence, including zero.
Rows with the same name follow the occurrence order in the sequence; an
explicit name such as MQ[2] addresses that occurrence directly. A table
range or selection keeps the occurrence ranks of the complete table.
save=true (or a file name) returns (and writes) the mtable of type 'errors' of the selected elements
with the same columns and the generated column ename, compact=true skips
the elements without errors. Partial saves decorate names when needed to
preserve their sequence occurrence on reloading.

