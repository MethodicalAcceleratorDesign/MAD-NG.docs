Taper
=====
.. _ch.cmd.taper:

The :var:`taper` command is used to compute, load, clear or save the tapering of the elements.

Command synopsis
----------------

.. code-block:: lua
    :caption: Synopsis of the :var:`taper` command with default setup.
    :name: fig-taper-synop

    local mtbl = taper {
      sequence=seq,     -- sequence (required)
      range=nil,        -- range of the sequence (or of the table)
      select=nil,       -- selector of the elements (see sequence:foreach)
      clear=false,      -- clear ktap first (true: nil, other: 0)
      taper=false,      -- compute ktap: true up to the fix point, n passes
      table=false,      -- mtable (or file name) of ktap to load
      save=false,       -- save ktap in a mtable (or file name)
      compact=false,    -- do not save the elements without ktap
      info=0,           -- information level (output on terminal)
      debug=0,          -- debugging information level (output on terminal)
      -- all the other attributes of track with the same meaning
    }

The :var:`taper` command supports the following attributes:

**sequence**
    Sequence. (no default, required).

**range**
    Range of the sequence (or of the table). (default: :literal:`nil`).

**select**
    Selector of the elements (see sequence:foreach). (default: :literal:`nil`).

**clear**
    Clear ktap first (true: nil, other: 0). (default: :literal:`false`).

**taper**
    Compute ktap: true up to the fix point, n passes. (default: :literal:`false`).

**table**
    Mtable (or file name) of ktap to load. (default: :literal:`false`).

**save**
    Save ktap in a mtable (or file name). (default: :literal:`false`).

**compact**
    Do not save the elements without ktap. (default: :literal:`false`).

**info**
    Information level (output on terminal), e.g. :const:`1` prints the passes and their maximum change of ktap, :const:`2` prints the ktap of each element. (default: :literal:`0`).

**debug**
    Debugging information level (output on terminal). (default: :literal:`0`).

The other attributes of :var:`track` are passed to the tracking of the reference particle, e.g. :literal:`X0` or :literal:`beam`, with :literal:`radiate=true` and :literal:`O0=0` enforced.

Description
-----------

The command taper sets the attribute ktap of the elements that have one (the thin and thick elements, default :const:`0`), i.e. the relative
change of their strengths (scaled by 1+ktap) compensating the energy sawtooth
due to the radiation losses, in the order: clear, compute, load, save.

- The tapering is computed by tracking the reference particle with damping
  radiation on the design orbit (transverse coordinates reset after each
  element): ktap is the mean of the relative momentum deviations at the entry
  and the exit of the element.
- taper=true repeats the passes up to the fix point (max change of ktap
  1e-15, at most 20 passes) as the losses depend on ktap, a number sets the
  number of passes.
- Elements shared in the sequence (e.g. repeated by a bline) share their ktap.
- Table rows with the same name follow the sequence occurrence order; an
  explicit name such as MQ[2] addresses that occurrence directly. A table
  range or selection keeps the occurrence ranks of the complete table.
  Partial saves decorate names when needed to preserve those ranks.
- track with taper=n (true: 3) computes ktap on the fly during the n first
  turns, using the X0 object marked ref=true (first tracked object by
  default). If this reference is lost, ktap is no longer updated.

Return values
-------------

The mtable of ktap if save is set (nil otherwise), with the columns:
name, kind, s, l, ktap, and the generated column ename.

Raised errors
-------------

taper triggers an error if the sequence is missing or invalid, or if the table
of ktap has no column name.

Examples
--------

.. code-block:: lua

    local sequence, beam, taper in MAD
    local quadrupole, sbend, rfcavity in MAD.element
    local printf in MAD.utility
    local pi in math
    local els = {}
    for c=0,3 do
      els[#els+1] = quadrupole('qf'..c) { at=10*c  , l=1, k1= 0.3 }
      els[#els+1] = sbend     ('ba'..c) { at=10*c+1, l=4, angle=pi/4 }
      els[#els+1] = quadrupole('qd'..c) { at=10*c+5, l=1, k1=-0.3 }
      els[#els+1] = sbend     ('bb'..c) { at=10*c+6, l=4, angle=pi/4 }
    end
    els[#els+1] = rfcavity 'rf' { at=40, volt=0.1, harmon=1, lag=0.4 }
    local seq = sequence 'ring' { l=40, refer='entry', table.unpack(els) }
    seq.beam = beam { particle='positron', energy=1 }
    local tbl = taper { sequence=seq, taper=true, save=true, compact=true }
    printf("%d %s %.6e\n", #tbl, tbl[1].name, tbl[1].ktap) -- 16 ba0 -1.085598e-06
                                           -- i.e. half of the loss U0/E/8 in ba0

