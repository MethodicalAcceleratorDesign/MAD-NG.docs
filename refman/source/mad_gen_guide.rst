Guide
=====
.. _ch.gen.guide:

This chapter chains the commands of MAD-NG on a small electron ring to show the usual workflow of the design of a ring: build a stable lattice, match its tunes and chromaticities, compute and reduce its resonance driving terms up to order 4, add RF cavities, and compute its optics with radiation. The five parts below form one script that runs as is (a few seconds), the outputs are given in comments. The details of each command are in the chapters :doc:`Elements <mad_gen_elements>`, :doc:`Sequences <mad_gen_sequence>`, :doc:`Twiss <mad_cmd_twiss>`, :doc:`Match <mad_cmd_match>` and :doc:`Taper <mad_cmd_taper>`, and in the online help, e.g. :expr:`help 'twiss'` or :expr:`help('**', 'madng-help.txt')` to write the whole help into a file.

Lattice
-------

The strengths of the elements are deferred expressions (:literal:`:=`) of knobs stored in a table, here :literal:`v`, such that the elements of a family share their strengths and :var:`match` can vary them by their names, e.g. :literal:`'v.kqf'`. The cells are sequences of length 10 m with the elements positioned by their entry (:literal:`refer='entry'`), the ring repeats the cell 16 times (:expr:`nc*cell`). The sbends define their strength :literal:`k0` from their :literal:`angle` for a positive unit charge: a ring of electrons uses a beam of positrons or the option :literal:`MAD.option.nocharge=true` (as MAD-X) set before creating the beam, otherwise the bends deflect in the wrong direction. Without RF cavities, the optics is 4D (5D with the momentum deviation as parameter) and :var:`twiss` gives the chromaticities :literal:`dq1` and :literal:`dq2` (:math:`dQ/dp_t`) from the normal form of the one-turn map.

.. code-block:: mad

    -- 1. lattice: families, cells, ring, beam -----------------------------------
    local beam, sequence, twiss, match, damap, taper in MAD
    local quadrupole, sbend, sextupole, octupole, rfcavity in MAD.element
    local printf in MAD.utility
    local pi in MAD.constant

    local v = { kqf=0.29, kqd=-0.29, ksf=0, ksd=0, ksh1=0, ksh2=0, koc=0 } -- knobs

    local qf  = quadrupole 'qf'  { l=0.5, k1 := v.kqf  } -- families: strengths
    local qd  = quadrupole 'qd'  { l=0.5, k1 := v.kqd  } -- are deferred expressions
    local sf  = sextupole  'sf'  { l=0.2, k2 := v.ksf  } -- of the knobs
    local sd  = sextupole  'sd'  { l=0.2, k2 := v.ksd  }
    local sh1 = sextupole  'sh1' { l=0.2, k2 := v.ksh1 }
    local sh2 = sextupole  'sh2' { l=0.2, k2 := v.ksh2 }
    local oc  = octupole   'oc'  { l=0.2, k3 := v.koc  }
    local nc  = 16                                       -- number of cells
    local bd  = sbend      'bd'  { l=2, angle=2*pi/(2*nc) }

    local cell = sequence 'cell' { l=10, refer='entry',  -- FODO cell of 10 m
      qf 'qf' { at=0 }, sf 'sf' { at=0.6 }, bd 'b1' { at=1 }, sh1 'sh1' { at=3.5 },
      oc 'oc' { at=4.2 }, qd 'qd' { at=5 }, sd 'sd' { at=5.6 }, bd 'b2' { at=6 },
      sh2 'sh2' { at=8.5 },
    }
    local ring = sequence 'ring' { refer='entry', nc*cell } -- 16 cells, 160 m
    ring.beam = beam { particle='positron', energy=1 }

    local tw = twiss { sequence=ring }
    printf("q1=%.6f q2=%.6f dq1=%.4f dq2=%.4f\n", tw.q1, tw.q2, tw.dq1, tw.dq2)
                              -- q1=2.433494 q2=1.822176 dq1=-1.3668 dq2=-1.6085

Tunes and chromaticities
------------------------

The tunes are matched with the two families of quadrupoles and the chromaticities with the two families of sextupoles, all together. The :literal:`command` is a deferred expression called at each iteration, its result is passed to the constraints. The matching converges in 16 calls of :var:`twiss`.

.. code-block:: mad

    local status, fmin, ncall = match {
      command := twiss { sequence=ring },
      variables = { rtol=1e-10,
        { var='v.kqf' }, { var='v.kqd' }, { var='v.ksf' }, { var='v.ksd' } },
      equalities = { tol=1e-8,
        { expr=\t -> t.q1 -2.40, name='q1'  }, { expr=\t -> t.q2 -1.85, name='q2'  },
        { expr=\t -> t.dq1-1   , name='dq1' }, { expr=\t -> t.dq2-1   , name='dq2' } },
      objective = { fmin=1e-10 }, maxcall=100,
    }
    printf("%s %d kqf=%.6f kqd=%.6f ksf=%.6f ksd=%.6f\n", status, ncall, v.kqf, v.kqd, v.ksf, v.ksd)
                                  -- FMIN 16 kqf=0.286897 kqd=-0.290635 ksf=0.234387 ksd=-0.304375

Resonance driving terms
-----------------------

The RDTs of order 3 and 4 are computed from the normal form of the one-turn map of order 4, i.e. :literal:`X0` is a damap of order 4 and :literal:`trkrdt` lists the names of the RDTs. With :literal:`observe=1`, only the end of the ring is analysed, which is ten times faster than all the elements and enough to optimize the RDTs at one location. The RDTs are minimized in the least squares sense with the harmonic sextupoles, the octupoles and the chromatic sextupoles, keeping the chromaticities: the residuals of the RDTs have a tolerance :literal:`tol=1` to be always fulfilled (i.e. minimized only), while the chromaticities have a strong weight and a small tolerance. Here the order 3 RDTs are dominated by the chromatic sextupoles and cannot be reduced with these knobs, while the order 4 RDTs are reduced in the least squares sense, e.g. :literal:`f2002` from 0.248 to 0.153 and :literal:`f0040` from 0.019 to 0.009, at the expense of :literal:`f2020`.

.. code-block:: mad

    local rdt = { 'f3000', 'f2100', 'f1020', 'f1002', 'f4000', 'f3100', 'f2020', 'f2002', 'f0040' }
    local function twrdt () -- order 4 maps, only $end analysed (observe=1)
      return twiss { sequence=ring, X0=damap { nv=6, mo=4 }, trkrdt=rdt, observe=1 }
    end
    local function prtrdt (t)
      for _,k in ipairs(rdt) do printf("%s=%.3e ", k, t[k][1]:cabs()) end print()
    end
    prtrdt(twrdt())
    local equ = { { expr=\t -> t.dq1-1, name='dq1', weight=100, tol=1e-4 }, -- kept
                  { expr=\t -> t.dq2-1, name='dq2', weight=100, tol=1e-4 } }
    for _,k in ipairs(rdt) do -- minimized: tol=1, i.e. always fulfilled
      equ[#equ+1] = { expr=\t -> t[k][1]:cabs(), name=k, tol=1 }
    end
    local status, fmin, ncall = match {
      command := twrdt(),
      variables = { rtol=1e-6,
        { var='v.ksf' }, { var='v.ksd' }, { var='v.ksh1' }, { var='v.ksh2' }, { var='v.koc' } },
      equalities = equ,
      objective = { method='LD_LMDIF', fmin=1e-10 }, maxcall=50,
    }
    local tr = twrdt() ; prtrdt(tr)
    printf("%s %d dq1=%.6f dq2=%.6f\n", status, ncall, tr.dq1, tr.dq2)

    -- f3000=3.221e-02 f2100=1.314e-01 f1020=1.206e-01 f1002=2.060e-01 f4000=1.480e-02
    -- f3100=1.935e-02 f2020=5.968e-02 f2002=2.483e-01 f0040=1.894e-02           (before)
    -- f3000=3.219e-02 f2100=1.313e-01 f1020=1.206e-01 f1002=2.060e-01 f4000=1.544e-02
    -- f3100=1.324e-02 f2020=9.338e-02 f2002=1.534e-01 f0040=9.108e-03           (after)
    -- MAXCALL 50 dq1=0.999999 dq2=0.999997

RF cavities
-----------

An RF cavity makes the optics 6D: :var:`twiss` then gives the synchrotron tune :literal:`q3`. In 6D, the chromaticities are :const:`0` by default; :literal:`chrom="56D"` gives those of the map without cavities, and :literal:`chrom="6D"` the chromaticities measured by an RF frequency shift, i.e. :math:`dQ/df` expressed versus :math:`p_t`. The cavity is placed after the 16 cells, the ring becomes 1 m longer. It is thin: a thick cavity of 0.5 m at this frequency (558 MHz, :math:`l = 0.93\lambda`) has a transit time factor :math:`\sin(\pi l/\lambda)/(\pi l/\lambda) = 0.075`, hence a synchrotron tune about 3.7 times smaller, converged with 4 slices, see :ref:`Minimum order <sec.intrg.minorder>`.

.. code-block:: mad

    local rf = rfcavity 'rf' { at=160, l=0, volt=1, harmon=300, lag=0.5 }  -- thin: no transit time
    local ring6 = sequence 'ring6' { refer='entry', l=161, nc*cell, rf }
    ring6.beam = ring.beam
    local t6 = twiss { sequence=ring6, chrom="6D" }
    printf("q1=%.6f q2=%.6f q3=%.6f dq1=%.4f dq2=%.4f\n", t6.q1, t6.q2, t6.q3, t6.dq1, t6.dq2)
                              -- q1=2.410686 q2=1.862671 q3=0.093371 dq1=1.0205 dq2=0.9860

The command prints the symplectic deviation of the two maps at the shifted RF frequencies, about :const:`1.2e-10`, since these maps are built at first order in the shift; they are symplectified before their tunes are computed. With :literal:`chrom="56D"`, :literal:`dq1` is :const:`1.0182`, i.e. the chromaticity of the map without cavity differs by 0.24% from the one measured by the frequency shift, since :literal:`q3` = 0.093 is not small (adiabatic limit).

Radiation
---------

With :literal:`radiate=true`, :var:`twiss` searches for the closed orbit with the energy lost by radiation and gives the equilibrium emittances :literal:`ex`, :literal:`ey`, :literal:`et` of the modes, :literal:`radint=true` adds the synchrotron radiation integrals and the damping partition numbers :literal:`jx` and :literal:`je`, and :literal:`beamsize=true` the rms beam sizes. The :var:`taper` command scales the strengths of the elements to compensate the energy sawtooth, see :doc:`Emittances <mad_cmd_emit>`. The occurrences of the repeated cells share their elements and hence their :literal:`ktap`, which cannot follow the sawtooth: :expr:`ring6:unique()` makes them distinct first. The closed orbit with radiation then drops from :math:`4.9\cdot 10^{-5}` m to :math:`1.4\cdot 10^{-8}` m, the energy sawtooth inside the elements (one :literal:`ktap` per element), while the tapering of the shared elements leaves it at :math:`4.3\cdot 10^{-5}` m. The emittance :literal:`ex` exceeds the emittance of Sands :math:`C_q\gamma^2 I_5/(J_x I_2)` by 0.37% with one slice per bend of :math:`2\pi/32`, the excitation and the damping being integrated by the slices of the tracking, see :doc:`Emittances <mad_cmd_emit>`.

.. code-block:: mad

    local tr = twiss { sequence=ring6, radiate=true, radint=true, beamsize=true }
    printf("ex=%.4e et=%.4e jx=%.4f je=%.4f sigx=%.4e\n", tr.ex, tr.et, tr.jx, tr.je, tr.sigx[1])
    ring6:unique()                            -- one ktap per occurrence of the cells
    taper { sequence=ring6, taper=true }      -- compensates the energy sawtooth
    local tt = twiss { sequence=ring6, radiate=true }
    printf("q1=%.6f q2=%.6f ex=%.4e\n", tt.q1, tt.q2, tt.ex)
    -- ex=4.9838e-07 et=2.8667e-06 jx=0.5547 je=2.4453 sigx=3.2710e-03
    -- q1=2.410687 q2=1.862671 ex=4.9839e-07
