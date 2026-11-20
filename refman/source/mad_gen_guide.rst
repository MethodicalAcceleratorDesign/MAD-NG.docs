Guide
=====
.. _ch.gen.guide:

This chapter chains the commands of MAD-NG on a small electron ring to show the usual workflow of the design of a ring: build a stable lattice, match its tunes and chromaticities, compute and reduce its resonance driving terms up to order 4, choose the orders of the maps and compute derivatives with respect to knobs, add RF cavities, and compute its optics with radiation. The six parts below form one script that runs as is (a few seconds), the outputs are given in comments. The details of each command are in the chapters :doc:`Elements <mad_gen_elements>`, :doc:`Sequences <mad_gen_sequence>`, :doc:`Twiss <mad_cmd_twiss>`, :doc:`Match <mad_cmd_match>`, :doc:`Differential Algebraic Maps <mad_mod_diffmap>` and :doc:`Taper <mad_cmd_taper>`, and in the online help, e.g. :expr:`help 'twiss'` or :expr:`help('**', 'madng-help.txt')` to write the whole help into a file.

Lattice
-------

The strengths of the elements are deferred expressions (:literal:`:=`) of knobs stored in a table, here :literal:`v`, such that the elements of a family share their strengths and :var:`match` can vary them by their names, e.g. :literal:`'v.kqf'`. The cells are sequences of length 10 m with the elements positioned by their entry (:literal:`refer='entry'`), the ring repeats the cell 16 times (:expr:`nc*cell`). The sbends define their strength :literal:`k0` from their :literal:`angle` for a positive charge: a ring of electrons uses a beam of positrons or the option :literal:`MAD.option.nocharge=true` (as MAD-X) set before creating the beam, otherwise the bends deflect in the wrong direction. Without RF cavities, the optics is 4D (5D with the momentum deviation as parameter) and :var:`twiss` gives the chromaticities :literal:`dq1` and :literal:`dq2` (:math:`dQ/dp_t`) from the normal form of the one-turn map.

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

Map orders and knobs
--------------------

The damap given in :literal:`X0` sets the orders of the Taylor expansion of the maps tracked by :var:`twiss`. Each variable has its own order: :expr:`damap{nv=6, mo=4}` keeps the monomials up to order 4 in all the variables, while :expr:`damap{xy=4, pt=1}` keeps the transverse variables at order 4 and :literal:`t`, :literal:`pt` at order 1, i.e. only the terms linear in :literal:`pt`. Without RF cavities nor radiation, :literal:`pt` is constant (5D) and the coefficients kept are exactly those of the full map, here with 155 coefficients per component instead of 210: the RDTs are identical. With RF cavities or radiation (6D), :literal:`t` and :literal:`pt` need the order of the transverse variables, :var:`track` warns otherwise.

The knobs become parameters of the map: the damap :expr:`damap{xy=2, np=2, pn={'dkqf','dkqd'}}` adds two parameters of order 1, which are added to the knobs, such that :var:`twiss` propagates the derivatives of the optics with respect to the knobs. The optical functions listed in :literal:`trkopt` are saved as columns, e.g. :literal:`mu1_10` is :math:`d\mu_1/dk_{qf}` (the exponents of the parameters follow :literal:`_`), whose last row is the derivative of the tune. Linear optics derivatives need the order 2 of the variables (mixed variable-knob terms). The knobs must be restored to numbers afterwards. The derivatives agree with the finite differences of the tunes.

.. code-block:: mad

    local function rdt4 (X0)
      local t = twiss { sequence=ring, X0=X0, trkrdt={'f2002','f0040'}, observe=1 }
      return t.f2002[1]:cabs(), t.f0040[1]:cabs(), X0.x:maxlen()
    end
    printf("f2002=%.10e f0040=%.10e ncoef=%d\n", rdt4(damap { nv=6, mo=4 }))
    printf("f2002=%.10e f0040=%.10e ncoef=%d\n", rdt4(damap { xy=4, pt=1 }))
    -- f2002=1.5341674680e-01 f0040=9.1079848923e-03 ncoef=210
    -- f2002=1.5341674680e-01 f0040=9.1079848923e-03 ncoef=155

    local X0 = damap { xy=2, np=2, pn={'dkqf','dkqd'} } -- knobs as parameters
    v.kqf, v.kqd = v.kqf+X0.dkqf, v.kqd+X0.dkqd
    local tk = twiss { sequence=ring, X0=X0, trkopt={'mu1_10','mu1_01','mu2_10','mu2_01'} }
    v.kqf, v.kqd = v.kqf:get0(), v.kqd:get0()            -- restore the numbers
    printf("dq1/dkqf=%.6f dq1/dkqd=%.6f dq2/dkqf=%.6f dq2/dkqd=%.6f\n",
           tk.mu1_10[#tk], tk.mu1_01[#tk], tk.mu2_10[#tk], tk.mu2_01[#tk])
    -- dq1/dkqf=9.874750 dq1/dkqd=4.778913 dq2/dkqf=-6.293936 dq2/dkqd=-12.749835

    local h, k0 = 1e-6, v.kqf                            -- finite differences
    v.kqf = k0+h ; local tp = twiss { sequence=ring }
    v.kqf = k0-h ; local tm = twiss { sequence=ring }
    v.kqf = k0
    printf("dq1/dkqf=%.6f dq2/dkqf=%.6f\n", (tp.q1-tm.q1)/(2*h), (tp.q2-tm.q2)/(2*h))
    -- dq1/dkqf=9.874750 dq2/dkqf=-6.293936

RF cavities
-----------

An RF cavity makes the optics 6D: :var:`twiss` then gives the synchrotron tune :literal:`q3`. In 6D, the chromaticities are :const:`0` by default; :literal:`chrom="56D"` gives those of the map without cavities, and :literal:`chrom="6D"` the chromaticities measured by an RF frequency shift, i.e. :math:`dQ/df` expressed versus :math:`p_t`. The cavity is placed after the 16 cells, the ring becomes 1 m longer.

.. code-block:: mad

    local rf = rfcavity 'rf' { at=160, l=0.5, volt=1, harmon=300, lag=0.5 }
    local ring6 = sequence 'ring6' { refer='entry', l=161, nc*cell, rf }
    ring6.beam = ring.beam
    local t6 = twiss { sequence=ring6, chrom="6D" }
    printf("q1=%.6f q2=%.6f q3=%.6f dq1=%.4f dq2=%.4f\n", t6.q1, t6.q2, t6.q3, t6.dq1, t6.dq2)
                              -- q1=2.410686 q2=1.862671 q3=0.093371 dq1=1.0206 dq2=0.9860

Radiation
---------

With :literal:`radiate=true`, :var:`twiss` searches for the closed orbit with the energy lost by radiation and gives the equilibrium emittances :literal:`ex`, :literal:`ey`, :literal:`et` of the modes, :literal:`radint=true` adds the synchrotron radiation integrals and the damping partition numbers :literal:`jx` and :literal:`je`, and :literal:`beamsize=true` the rms beam sizes. The :var:`taper` command scales the strengths of the elements to compensate the energy sawtooth, see :doc:`Emittances <mad_cmd_emit>`.

.. code-block:: mad

    local tr = twiss { sequence=ring6, radiate=true, radint=true, beamsize=true }
    printf("ex=%.4e et=%.4e jx=%.4f je=%.4f sigx=%.4e\n", tr.ex, tr.et, tr.jx, tr.je, tr.sigx[1])
    taper { sequence=ring6, taper=true }      -- compensates the energy sawtooth
    local tt = twiss { sequence=ring6, radiate=true }
    printf("q1=%.6f q2=%.6f ex=%.4e\n", tt.q1, tt.q2, tt.ex)
    -- ex=5.1140e-07 et=2.8647e-06 jx=0.5547 je=2.4453 sigx=3.3052e-03
    -- q1=2.410687 q2=1.862671 ex=5.1139e-07
