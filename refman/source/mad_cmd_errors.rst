Errors
======
.. _ch.cmd.errors:

The :var:`errors` command assigns, loads, clears or saves the field errors, the alignment errors and the monitor read errors of the elements of a sequence. The field errors are always used by the tracking, while the alignment errors are used only by the commands with :literal:`misalign=true`, see :ref:`Misalignment <sec.elm.misalign>` in the chapter :doc:`Elements <mad_gen_elements>` and the methods :literal:`misalign`, :literal:`ealign` and :literal:`align` of the :doc:`sequences <mad_gen_sequence>`.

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
    The *sequence* of the elements. (no default, required).

**range**
    A *range* restricting the elements of the sequence, or the rows of the table to load, see the :literal:`foreach` methods of the :doc:`sequences <mad_gen_sequence>` and the :doc:`mtables <mad_gen_mtable>`. (default: :const:`nil`).

**select**
    A *selector* of the elements of the sequence (or of the rows of the table), see the :literal:`foreach` methods. (default: :const:`nil`).

**clear**
    A *logical* specifying to clear first the field errors, the monitor read errors and the alignment errors of the selected elements. (default: :const:`false`).

**table**
    An *mtable* or the name of a TFS file of errors to load, see :ref:`Errors mtable <sec.errors.mtable>`. (default: :const:`false`).

**align**
    A *mappable* :literal:`{dx, dy, dz, dphi, dtheta, dpsi}` of alignment errors [m] and [rad], or a *callable* :literal:`(elm)` returning it, assigned to the selected elements except the special elements and the patches. The translations and the rotations of the element frame are applied at its entry as the MAD-X :literal:`EALIGN`, where :literal:`dtheta`, :literal:`dphi` and :literal:`dpsi` are the rotations around the :math:`y`, :math:`x` and :math:`s` axes. The sub-elements must use their attribute :literal:`misalign` instead (an error is raised). (default: :const:`false`).

**fcomp**
    A *mappable* :literal:`{dknl={...}, dksl={...}}` of integrated normal and skew multipole errors, or a *callable* :literal:`(elm)` returning it, assigned to the attributes :literal:`dknl` and :literal:`dksl` of the selected thin and thick elements, where :literal:`dknl[1]` is the dipole error [rad], :literal:`dknl[2]` the quadrupole error [m\ :math:`^{-1}`], etc. (default: :const:`false`).

**mrerr**
    A *mappable* :literal:`{mredx, mredy, mresx, mresy}` of monitor read errors, i.e. offsets [m] and relative scalings [1], or a *callable* :literal:`(elm)` returning it, assigned to the attribute :literal:`merr` of the selected monitors and used by the :doc:`correct <mad_cmd_correct>` command with :literal:`monerr`. (default: :const:`false`).

**fadd**
    A *logical* specifying to add the field errors of :literal:`fcomp` to the existing ones instead of replacing them. (default: :const:`false`).

**save**
    A *logical* or the name of a TFS file specifying to save the errors in a returned *mtable*, also written in the file if a name is given. (default: :const:`false`).

**compact**
    A *logical* specifying to save only the elements with errors. (default: :const:`false`).

**info**, **debug**
    A *number* specifying the information and the debugging levels. (default: :const:`nil`).

The operations take place in the order: clear, load, assign :literal:`align`, :literal:`fcomp` and :literal:`mrerr`, then save. The elements with a name starting by :literal:`$` are skipped. The attributes :literal:`align`, :literal:`fcomp` and :literal:`mrerr` can contain deferred expressions evaluated for each element, e.g. :expr:`align={dx:=1e-4*randn()}` gives a different random :literal:`dx` to each element, while a *callable* computes the errors from the element, e.g. :expr:`fcomp=\e -> {dknl={0, 1e-3*e.k1*e.l}}` for a relative quadrupole error. The functions :literal:`randseed` and :literal:`randtn` of the :doc:`random <mad_mod_randnum>` module give reproducible and truncated Gaussian errors.

The alignment errors belong to each occurrence of an element in the sequence, even when the same element object is reused, while the field and the monitor errors are attributes of the element shared by its occurrences: the method :literal:`unique` of the sequences gives independent elements.

.. _sec.errors.mtable:

Errors mtable
-------------

The :var:`errors` command returns an *mtable* if :literal:`save` is set (:const:`nil` otherwise), named after the sequence, of type :literal:`"errors"`, with the columns :literal:`name`, :literal:`k0l`, :literal:`k0sl`, ..., :literal:`k20l`, :literal:`k20sl` (field errors), :literal:`dx`, :literal:`dy`, :literal:`ds` (holding :literal:`dz`, MAD-X name), :literal:`dphi`, :literal:`dtheta`, :literal:`dpsi` (alignment errors), :literal:`mredx`, :literal:`mredy`, :literal:`mresx`, :literal:`mresy` (monitor read errors), and the generated column :literal:`ename` (the name of the element).

The :literal:`table` attribute loads the same columns from an *mtable* or a TFS file, e.g. from the MAD-X :literal:`ESAVE` command, with the required column :literal:`name`, where the names of the columns are not case sensitive, :literal:`dz` has precedence over :literal:`ds` (even zero), and the MAD-X columns :literal:`mrex`, :literal:`mrey`, :literal:`mscalx`, :literal:`mscaly` are accepted for the monitor read errors. The loaded errors replace the existing ones, and the elements of the table not found in the sequence are ignored with a warning if they have non-zero errors. The rows with the same name follow the order of the occurrences in the sequence, an explicit name such as :literal:`MQ[2]` addresses the second occurrence directly, a range or a selection of the table keeps the ranks of the occurrences of the complete table, and the partial saves decorate the names when needed to preserve these ranks when reloading.

Examples
--------

The following example assigns field and alignment errors to the quadrupoles, saves them and clears them:

.. code-block:: mad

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


The following example assigns random alignment errors and relative field errors:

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
             fcomp=\e -> {dknl={0, 1e-3*e.k1*e.l}} }
    print(seq:ealign(seq.qf).dx ~= seq:ealign(seq.qd).dx) -- true
    print(seq.qf.dknl[2], seq.qd.dknl[2])                 -- 0.0003 -0.0003

Verified properties
-------------------

A field error :literal:`fcomp={dknl={0, dk}}` assigned to the quadrupole :literal:`qf` of the first example above (proton of 450 GeV) is an integrated gradient added to the thick quadrupole. The tune shift of :var:`twiss` equals the first order

.. math::

   \Delta Q_1 = \frac{dk}{4\pi l}\int\beta_{11}\,ds

(Simpson's rule on 100 slices) to :math:`2.7\cdot 10^{-6}` for :math:`dk=10^{-5}` and :math:`2.7\cdot 10^{-5}` for :math:`10^{-4}`, i.e. the deviation of order 2 grows linearly with the error. The dipole errors are verified by the closed orbit of a thin kick at the end of the ring of eight FODO cells (protons of 20 GeV) described in :doc:`Misalignments <mad_phy_alignments>`, with the errors assigned to a thin multipole. The table gives the largest difference at all the elements to the closed orbit formula of the kick, relative to the largest orbit (:math:`6\cdot 10^{-6}` m for a kick of :math:`10^{-6}`). The kick of :literal:`dknl[1]` is :math:`-` its value on :math:`p_x`, i.e. toward :math:`-x` as a positive bending angle, and the kick of :literal:`dksl[1]` is :math:`+` its value on :math:`p_y`, as for the strengths :literal:`knl` and :literal:`ksl`:

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Error
     - Value
     - Largest relative difference
   * - :literal:`dknl[1]`
     - 1e-6
     - 1.3e-6
   * -
     - 1e-5
     - 1.3e-5
   * - :literal:`dksl[1]`
     - 1e-6
     - 2.1e-12
   * -
     - 1e-5
     - 2.1e-10

The difference of :literal:`dknl[1]` is the second order orbit of the bends, proportional to the kick. The alignment errors are verified in :doc:`Misalignments <mad_phy_alignments>`.
