Taper
=====
.. _ch.cmd.taper:

The :var:`taper` command computes, clears, loads or saves the tapering of the elements, i.e. their attribute :literal:`ktap` that scales their strengths by :math:`1+k_{\text{tap}}` to compensate the energy sawtooth due to the radiation losses. The attribute :literal:`ktap` belongs to the thin and thick elements (default: :const:`0`), and the elements shared in the sequence (e.g. repeated by a :var:`bline`) share their :literal:`ktap`, unless the method :literal:`unique` of the sequence makes them distinct first, see the verified properties below. The tapering can also be computed on the fly by the :var:`track` command with its attribute :literal:`taper`, see :doc:`Emittances <mad_cmd_emit>`.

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
    The *sequence* of the elements to taper. (no default, required).

**range**
    A *range* restricting the elements of the sequence to clear, to save and to track, or the rows of the table to load, see the :literal:`foreach` methods of the :doc:`sequences <mad_gen_sequence>` and the :doc:`mtables <mad_gen_mtable>`. (default: :const:`nil`).

**select**
    A *selector* of the elements of the sequence (or of the rows of the table) to clear, to save or to load, see the :literal:`foreach` methods. (default: :const:`nil`).

**clear**
    A *logical* or a *number* specifying to clear :literal:`ktap` first, set to :const:`nil` (i.e. the default :const:`0` of the element class) for :const:`true`, or to :const:`0` otherwise. (default: :const:`false`).

**taper**
    A *logical* or a *number* specifying to compute :literal:`ktap`: :const:`true` repeats the passes up to the fixed point, i.e. a maximum change of :literal:`ktap` below :math:`10^{-15}` with at most 20 passes, as the losses depend on :literal:`ktap`, and a *number* sets the number of passes. (default: :const:`false`).

**table**
    An *mtable* or the name of a TFS file with the columns :literal:`name` (required) and :literal:`ktap` (:const:`0` if missing) to load in the elements of the same names. (default: :const:`false`).

**save**
    A *logical* or the name of a TFS file specifying to save :literal:`ktap` in a returned *mtable*, also written in the file if a name is given. (default: :const:`false`).

**compact**
    A *logical* specifying to save only the elements with a non-zero :literal:`ktap`. (default: :const:`false`).

**info**
    A *number* specifying the information level, e.g. :const:`1` prints the passes and their maximum change of :literal:`ktap`, :const:`2` prints the :literal:`ktap` of each element. (default: :const:`0`).

**debug**
    A *number* specifying the debugging information level. (default: :const:`0`).

The other attributes of :var:`track` are passed to the tracking of the reference particle, e.g. :literal:`X0` or :literal:`beam`, with :literal:`radiate=true` and :literal:`O0=0` enforced. The operations take place in the order: clear, compute, load and save.

Taper mtable
------------

The :var:`taper` command returns an *mtable* if :literal:`save` is set (:const:`nil` otherwise), named after the sequence, of type :literal:`"taper"`, with the columns :literal:`name`, :literal:`kind`, :literal:`s` (position of the entry of the element [m]), :literal:`l` (length [m]), :literal:`ktap`, and the generated column :literal:`ename` (the name of the element). The markers :literal:`$start` and :literal:`$end` are not saved.

The rows with the same name follow the order of the occurrences in the sequence, and an explicit name such as :literal:`MQ[2]` addresses the second occurrence directly. A range or a selection of the table keeps the ranks of the occurrences of the complete table, and the partial saves decorate the names when needed to preserve these ranks. The elements of the table not found in the sequence are ignored with a warning if their :literal:`ktap` is not zero (or if the column :literal:`ktap` is missing).

Tapering
--------

The tapering is computed by tracking the reference particle (the first object of :literal:`X0`) through the sequence with the damping radiation on the design orbit, i.e. its transverse coordinates are reset to zero at the entry of each element. The :literal:`ktap` of each element is the mean of the relative momentum deviations :math:`\delta_p` of the particle at its entry and at its exit. A warning is emitted if the reference particle is unstable, singular or lost.

The :var:`track` command with :literal:`taper=n` (:const:`true` means 3) computes :literal:`ktap` on the fly during the :math:`n` first turns from the object of :literal:`X0` marked :literal:`ref=true` (the first tracked object by default), and stops updating :literal:`ktap` if this reference is lost.

The commands :doc:`cofind <mad_cmd_cofind>` and :doc:`twiss <mad_cmd_twiss>` with :literal:`taper=true` converge the closed orbit and the :literal:`ktap` together. These two conditions alone have no unique solution: the same shift :math:`c` added to all the :literal:`ktap` and to :math:`\delta_p` of the orbit changes neither the optics, which depends on :math:`(1+k_{\text{tap}})/(1+\delta_p)`, nor the path length. The shift is fixed by the :math:`\delta_p` of the closed orbit at the start of the sequence, kept to the one of the initial orbit, i.e. the sum of :literal:`X0`, :literal:`O0` and :literal:`deltap` (default :const:`0`). With :literal:`taper=n` instead, :math:`\delta_p` at the start follows from the :math:`n` updates of :literal:`ktap`. The start of the sequence (see :literal:`cycle` of the :doc:`sequences <mad_gen_sequence>`) selects the place where this :math:`\delta_p` is imposed. With the command :var:`taper`, the shift is fixed by its reference particle instead (see below), hence the two ways give closed orbits of different energies, and emittances scaling as :math:`(1+\delta_p)^3` (:math:`\gamma^2` of the equilibrium and the momentum of the coordinates normalized by :math:`P_0`). E.g. FCC-ee :math:`t\bar t` (positrons of 182.5 GeV, :literal:`option.nocharge=true`, one slice per element): :expr:`twiss` with :literal:`taper=true` gives :math:`\delta_p = 2.2\cdot 10^{-8}` at the start and :literal:`ex` = 1.51298e-9 m, whatever the initial :literal:`ktap` (0 or :math:`10^{-3}` in the bends and the quadrupoles) and the previous calls to :math:`9.1\cdot 10^{-8}` relative (:literal:`cotol` :math:`=10^{-8}`), the closed orbit being found in 7 iterations from :literal:`ktap` = 0 and 5 from the previous :literal:`ktap`, while the command :var:`taper` followed by :var:`twiss` without taper gives :math:`\delta_p = -6.28\cdot 10^{-4}` and :literal:`ex` = 1.51016e-9 m, i.e. :math:`-1.86\cdot 10^{-3}` relative to the former against :math:`3\delta_p = -1.88\cdot 10^{-3}`.

Examples
--------

The following example tapers a small electron ring with an RF cavity and saves the non-zero values of :literal:`ktap`:

.. code-block:: mad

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
    printf("%d %s %.6e\n", #tbl, tbl[1].name, tbl[1].ktap) -- 16 ba0 -1.085597e-06
                                           -- i.e. half of the loss U0/E/8 in ba0

Verified properties
-------------------

The effect of the tapering on the closed orbit with radiation was checked on a ring of 20 FODO cells of 10 m (positrons of 3 GeV; quadrupoles of 0.5 m, :math:`k_1=\pm 0.6`, at 0 and 5 m, sector bends of 2 m and :math:`\pi/20` at 1 and 6 m; one thin RF cavity of 3 MV at the start, :literal:`harmon=40`, :literal:`lag=0.5`; :literal:`nslice=4`). Without tapering, the energy sawtooth, :math:`p_t` from :math:`-9.41\cdot 10^{-5}` to :math:`9.35\cdot 10^{-5}`, gives a horizontal closed orbit up to :math:`3.1\cdot 10^{-4}` m (below :math:`10^{-14}` m without radiation). The closed orbits are computed by :var:`twiss` with :literal:`radiate=true`, after the command :var:`taper` with :literal:`taper=true`:

.. table:: Largest horizontal closed orbit :math:`|x|` at the exits of the elements, and range of :math:`p_t`.

   +-----------------------+---------------------+-----------+--------------------------+---------------------------+
   | Elements              | :literal:`X0`       | x [m]     | smallest :math:`p_t`     | largest :math:`p_t`       |
   +=======================+=====================+===========+==========================+===========================+
   | no tapering           |                     | 3.07e-4   | -9.41e-5                 | 9.35e-5                   |
   +-----------------------+---------------------+-----------+--------------------------+---------------------------+
   | distinct              | 6D closed orbit     | 4.31e-8   | -9.41e-5                 | 9.35e-5                   |
   +                       +---------------------+-----------+--------------------------+---------------------------+
   |                       | 0                   | 4.32e-8   | -1.88e-4                 | -1.3e-8                   |
   +-----------------------+---------------------+-----------+--------------------------+---------------------------+
   | shared (20 cells)     | 6D closed orbit     | 3.07e-4   | -1.83e-4                 | 4.3e-6                    |
   +                       +---------------------+-----------+--------------------------+---------------------------+
   |                       | 0                   | 3.07e-4   | -2.77e-4                 | -8.9e-5                   |
   +-----------------------+---------------------+-----------+--------------------------+---------------------------+

- **Distinct elements:** with one element per position, the tapering reduces the closed orbit by a factor :math:`7\cdot 10^3`, the energy sawtooth being unchanged.
- **Shared elements:** with a ring built from repeated cells (:expr:`N*cell`), the 20 occurrences of each element share one :literal:`ktap`, which cannot follow the sawtooth along the ring. The tapering then only scales all the strengths by a common factor, which shifts the energy of the closed orbit and leaves the orbit unchanged. The method :literal:`unique` of the :doc:`sequences <mad_gen_sequence>` replaces the repeated occurrences by children of their element, with names given by an optional format, e.g. :expr:`ring:unique()` or :expr:`ring:unique "%s_%d"` before :var:`taper`. Each occurrence then gets its own :literal:`ktap`.
- **Reference particle:** the :literal:`ktap` follow the reference particle tracked from :literal:`X0`. Starting from :literal:`X0=0` instead of the 6D closed orbit adds a common offset to all the :literal:`ktap`, which shifts the energy of the tapered closed orbit but does not change the corrected orbit. Here the particle enters the first cell at the energy of the reference, the cavity giving no energy at :math:`t=0`, i.e. half of the loss per turn (:math:`9.4\cdot 10^{-5}`) below the closed orbit after the cavity, and the energy of the tapered closed orbit is shifted by this value. The closed orbit of :var:`cofind` with :literal:`radiate=true` as :literal:`X0` avoids this offset.
