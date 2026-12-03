Guide
=====
.. _ch.gen.guide:

This chapter follows the design of a small ring, from the lattice to the radiation, one command at a time. Each section explains what is computed and why, then gives the code and its output. The sections are the parts of a single script, i.e. each one uses the variables of the previous ones, which runs as is in a few seconds. Save it in a file, e.g. :file:`guide.mad`, and run :literal:`mad guide.mad`. The outputs are given in comments.

Lattice
-------

The ring is made of 16 identical FODO cells of 10 m. Three ideas are used:

- **Knobs.** The strengths are kept in a table :literal:`v`, and the elements read them through a deferred expression, written :literal:`:=`. Changing :literal:`v.kqf` changes all the focusing quadrupoles, and :var:`match` can vary the knob by its name :literal:`'v.kqf'`.
- **Families.** An element given with a name and attributes, e.g. :expr:`quadrupole 'qf' {...}`, is a class. The elements placed in the cell are its children and share its strength.
- **Repetition.** The ring is the cell repeated 16 times, written :expr:`nc*cell`.

The elements are positioned by their entry (:literal:`refer='entry'`). The bends define their dipole strength from their angle, :math:`k_0 = \text{angle}/l`, for a particle of positive unit charge, hence the beam is made of positrons. A beam of electrons needs :literal:`MAD.option.nocharge=true` set before the beam is created, otherwise the bends deflect in the wrong direction.

.. code-block:: mad

    local beam, sequence, twiss in MAD
    local quadrupole, sbend, sextupole, octupole, monitor,
          hkicker, vkicker, rfcavity in MAD.element
    local printf in MAD.utility
    local pi in MAD.constant

    local nc = 16                                            -- number of cells
    local v  = { kqf=0.29, kqd=-0.29, ksf=0, ksd=0, kof=0, koh=0, kod=0 } -- knobs

    local qf = quadrupole 'qf' { l=0.5, k1 := v.kqf }        -- families
    local qd = quadrupole 'qd' { l=0.5, k1 := v.kqd }
    local sf = sextupole  'sf' { l=0.2, k2 := v.ksf }
    local sd = sextupole  'sd' { l=0.2, k2 := v.ksd }
    local of = octupole   'of' { l=0.2, k3 := v.kof }
    local oh = octupole   'oh' { l=0.2, k3 := v.koh }
    local od = octupole   'od' { l=0.2, k3 := v.kod }
    local bd = sbend      'bd' { l=2, angle=2*pi/(2*nc) }

    local cell = sequence 'cell' { l=10, refer='entry',
      qf 'qf' { at=0   }, monitor 'bh' { at=0.52 }, hkicker 'ch' { at=0.55 },
      sf 'sf' { at=0.6 }, of 'of' { at=0.8 }, bd 'b1' { at=1 }, oh 'oh' { at=3.5 },
      qd 'qd' { at=5   }, monitor 'bv' { at=5.52 }, vkicker 'cv' { at=5.55 },
      sd 'sd' { at=5.6 }, od 'od' { at=5.8 }, bd 'b2' { at=6 },
    }
    local ring = sequence 'ring' { refer='entry', nc*cell }  -- 160 m
    ring.beam = beam { particle='positron', energy=1 }       -- energy in GeV

Optics
------

The command :var:`twiss` computes the closed orbit, the one-turn map and the optical functions along the sequence, and returns them in a table, an *mtable*. The columns are read by name, e.g. :literal:`tw.beta11`, and the scalars of the header, e.g. the tunes, in the same way. The first index is the mode and the second the plane, hence :literal:`beta11` is :math:`\beta_x` and :literal:`beta22` is :math:`\beta_y` without coupling. The dispersion :literal:`dx` and the chromaticities :literal:`dq1`, :literal:`dq2` are derivatives with respect to :math:`p_t`; for derivatives with respect to :math:`\delta`, use :literal:`dpder=true` or multiply by :math:`\beta_0` (here :math:`\beta_0 \approx 1`). Without RF cavity, the map is 4D (5D with :math:`p_t` as a parameter). With :literal:`observe=1`, only the end of the sequence is kept in the table.

.. code-block:: mad

    local tw = twiss { sequence=ring }
    printf("q1=%.6f q2=%.6f dq1=%.4f dq2=%.4f\n", tw.q1, tw.q2, tw.dq1, tw.dq2)
                              -- q1=2.433494 q2=1.822176 dq1=-1.3668 dq2=-1.6085
    for _,n in ipairs{'qf', 'b1', 'qd', 'b2'} do
      local i = tw:index_of(n)
      printf("%-3s s=%6.2f beta11=%8.4f beta22=%8.4f dx=%.4f\n",
              n, tw.s[i], tw.beta11[i], tw.beta22[i], tw.dx[i])
    end                       -- qf  s=  0.50 beta11= 15.1927 beta22= 10.1502 dx=5.2380
                              -- b1  s=  3.00 beta11= 10.3782 beta22= 14.9004 dx=4.3506
                              -- qd  s=  5.50 beta11=  7.4962 beta22= 20.0946 dx=3.7604
                              -- b2  s=  8.00 beta11= 11.2126 beta22= 13.7955 dx=4.5090

Tunes and chromaticities
------------------------

The command :var:`match` varies knobs to satisfy constraints. Here it varies four knobs, the two quadrupole and the two sextupole families, to satisfy four equalities. The attribute :literal:`command` is a deferred expression called at each iteration, and its result, the table of :var:`twiss`, is passed to the expressions of the constraints, which are the differences with the wanted values. With :literal:`observe=1` each call costs as little as possible. The search stops when the objective is below :literal:`fmin`, here after 16 calls of :var:`twiss`. Other features, e.g. limits and bounds, inequalities and other optimizers, are described in :doc:`Match <mad_cmd_match>`.

.. code-block:: mad

    local match in MAD
    local status, fmin, ncall = match {
      command := twiss { sequence=ring, observe=1 },
      variables  = { rtol=1e-10,
        { var='v.kqf' }, { var='v.kqd' }, { var='v.ksf' }, { var='v.ksd' } },
      equalities = { tol=1e-8,
        { expr=\t -> t.q1 -2.40, name='q1'  }, { expr=\t -> t.q2 -1.85, name='q2'  },
        { expr=\t -> t.dq1-1   , name='dq1' }, { expr=\t -> t.dq2-1   , name='dq2' } },
      objective  = { fmin=1e-10 }, maxcall=100,
    }
    printf("%s %d kqf=%.6f kqd=%.6f ksf=%.6f ksd=%.6f\n",
            status, ncall, v.kqf, v.kqd, v.ksf, v.ksd)
                   -- FMIN 16 kqf=0.286897 kqd=-0.290635 ksf=0.234387 ksd=-0.304375

Geometry and output files
-------------------------

The command :var:`survey` computes the geometry of the reference orbit in the global frame. The ring must close: the end of the sequence is at the origin and the direction :math:`\theta` has turned by :math:`2\pi`, negatively since a positive angle bends toward :math:`-x`. The tables of the commands are written in TFS files by the method :literal:`write`, with the name of the file (the extension :literal:`.tfs` is added) and the list of the columns wanted.

.. code-block:: mad

    local survey in MAD
    local sv = survey { sequence=ring }
    local n  = #sv
    printf("closure: %.0e m, theta=%.6f\n", math.abs(sv.x[n])+math.abs(sv.z[n]), sv.theta[n])
                              -- closure: 9e-14 m, theta=-6.283185
    twiss { sequence=ring }:write('ring', {'name', 'kind', 's', 'beta11', 'beta22', 'dx'})

Amplitude detuning and RDTs
---------------------------

The nonlinear optics is read from the normal form of the one-turn map. The map is a *damap*, a truncated Taylor expansion around the closed orbit, of order 3 here since the detuning with the action is a term of order 4 in the Hamiltonian and of order 3 in the map. The detuning is linear in the strengths of the octupoles, hence three families at three different beta functions can cancel the three terms :math:`\partial q_1/\partial J_x`, :math:`\partial q_1/\partial J_y` and :math:`\partial q_2/\partial J_y` (the actions are twice the Courant-Snyder actions, see :doc:`Normal Forms <mad_phy_nforms>`). The matching converges to the rounding in 9 calls.

.. code-block:: mad

    local track, damap in MAD
    local normal in MAD.gphys
    local function anh ()                                    -- detuning of the ring
      local _, m = track { sequence=ring, X0=damap{xy=3}, save=false }
      local nf = normal(m[1])
      return { nf:anhx{1,0}, nf:anhx{0,1}, nf:anhy{0,1}, q1=nf:q1() }
    end
    local a = anh()
    printf("%.4f %.4f %.4f\n", a[1], a[2], a[3])             -- 0.0644 -1.1434 -0.4788
    local status, fmin, ncall = match {
      command := anh(),
      variables  = { { var='v.kof' }, { var='v.koh' }, { var='v.kod' } },
      equalities = { tol=1e-8,
        { expr=\a -> a[1] }, { expr=\a -> a[2] }, { expr=\a -> a[3] } },
      objective  = { fmin=1e-10 }, maxcall=50,
    }
    printf("%s %d %.6f %.6f %.6f\n", status, ncall, v.kof, v.koh, v.kod)
                                                  -- FMIN 9 0.247867 -1.258875 0.896606

The resonance driving terms (RDTs) are computed by :var:`twiss` along the sequence when their names are listed in :literal:`trkrdt`, from a damap of order at least the degree of the term (here 4 for :literal:`f4000`). With :literal:`observe=1`, only the end of the ring is analysed:

.. code-block:: mad

    local rdt = {'f3000', 'f1020', 'f4000'}
    local tr = twiss { sequence=ring, X0=damap{xy=4}, trkrdt=rdt, observe=1 }
    for _,k in ipairs(rdt) do printf("|%s|=%.3e ", k, tr[k][1]:cabs()) end print()
                              -- |f3000|=3.221e-02 |f1020|=1.206e-01 |f4000|=1.656e-02

Tracking
--------

The command :var:`track` follows particles through the same maps. The next example checks the detuning by tracking: with only the octupoles of the family :literal:`of` (:math:`k_3 = 200`), a particle starting at :math:`x_0` is tracked over 1024 turns, and its tune is the maximum of the windowed Fourier sum of its signal at the end of the turns, refined to :math:`10^{-9}`. It is compared with the prediction of the normal form, :math:`q_1 + (\partial q_1/\partial J_x)\,J_x` with :math:`J_x = \gamma_x x_0^2` at the start.

.. code-block:: mad

    v.kof, v.koh, v.kod = 200, 0, 0
    local a  = anh()
    local tw = twiss { sequence=ring, observe=1 }
    local function tune (x)
      local n, sin, cos = #x, math.sin, math.cos
      local function amp (q)
        local c, s = 0, 0
        for k=1,n do
          local w = sin(pi*(k-0.5)/n)^2*x[k]
          c, s = c+w*cos(2*pi*q*k), s+w*sin(2*pi*q*k)
        end
        return c*c+s*s
      end
      local q, h = a.q1, 1/n
      while h > 1e-9 do
        local l, m, r = amp(q-h), amp(q), amp(q+h)
        if l > m and l > r then q = q-h elseif r > m then q = q+h else h = h/2 end
      end
      return q
    end
    for _,x0 in ipairs{5e-4, 1e-3, 2e-3} do
      local t = track { sequence=ring, X0={x=x0}, nturn=1024, observe=1 }
      local J = tw.gama11[1]*x0^2
      local q, p = tune(t.x), tw.q1%1 + a[1]*J
      printf("x0=%.1e tracked=%.8f predicted=%.8f diff=%.2e\n", x0, q, p, q-p)
    end           -- x0=5.0e-04 tracked=0.40005029 predicted=0.40005029 diff=6.72e-09
                  -- x0=1.0e-03 tracked=0.40020120 predicted=0.40020115 diff=5.67e-08
                  -- x0=2.0e-03 tracked=0.40080499 predicted=0.40080459 diff=4.02e-07

The tune without detuning is 0.4, i.e. the octupoles shift it by :math:`5.0\cdot 10^{-5}`, :math:`2.0\cdot 10^{-4}` and :math:`8.0\cdot 10^{-4}`. The difference between the tracked and the predicted tunes is at most :math:`1.3\cdot 10^{-4}`, :math:`2.8\cdot 10^{-4}` and :math:`5.0\cdot 10^{-4}` of this shift and grows about as :math:`x_0^3`: the matched sextupoles distort the action, linear in :math:`x_0` relative to :math:`J_x`. It changes its sign with :math:`x_0`: for :math:`-x_0`, the differences are :math:`-8.2\cdot 10^{-9}`, :math:`-7.2\cdot 10^{-8}` and :math:`-6.3\cdot 10^{-7}`. With the sextupoles off, it is :math:`1.3\cdot 10^{-9}` at :math:`x_0=10^{-3}` and :math:`-4.5\cdot 10^{-8}` at :math:`2\cdot 10^{-3}`.

Errors and orbit correction
---------------------------

The command :var:`errors` assigns random errors to the elements, here misalignments of 0.1 mm rms of the quadrupoles in both planes, and :literal:`misalign=true` takes them into account in the tracking. The repeated cells share their elements: :expr:`ring:unique('%s.%d')` first makes them distinct elements with distinct names, e.g. :literal:`'bh.3'`. Distinct names matter for :var:`correct`, where the correctors of the same name share one strength: with :expr:`ring:unique()` alone, the copies of a corrector keep its name and the 16 correctors of a plane are a single unknown, which cannot correct the orbit.

.. code-block:: mad

    local errors, correct in MAD
    local randseed, randn in MAD.gmath
    v.kof, v.koh, v.kod = 0, 0, 0
    ring:unique('%s.%d')
    local model = twiss { sequence=ring }                    -- without errors
    randseed(1)
    errors { sequence=ring, select={pattern='^q[fd]'},
             align={ dx:=1e-4*randn(), dy:=1e-4*randn() } }
    local orbit = twiss { sequence=ring, misalign=true }     -- with errors
    correct { sequence=ring, model=model, orbit=orbit, method='svd' }
    local after = twiss { sequence=ring, misalign=true }
    printf("rms before x=%.3e y=%.3e m\n", orbit.x:rms(), orbit.y:rms())
    printf("rms after  x=%.3e y=%.3e m\n", after.x:rms(), after.y:rms())
                                       -- rms before x=4.507e-04 y=3.840e-04 m
                                       -- rms after  x=1.431e-05 y=1.417e-05 m

RF cavity
---------

An RF cavity makes the motion 6D, and :var:`twiss` gives the synchrotron tune :literal:`q3`. Here the cavity is thin and placed after the 16 cells, which are those of the first section, without errors. The attribute :literal:`lag` is in units of :math:`2\pi`, and :literal:`lag=0.5` is the stable phase above transition. In 6D, the longitudinal position oscillates and the chromaticities of the normal form are :const:`0`: :literal:`chrom="6D"` gives the chromaticities measured by a shift of the RF frequency. The command prints the deviation from symplecticity of the two maps used, about :const:`1.2e-10`, since they are built at first order in the shift and then symplectified.

.. code-block:: mad

    local rf = rfcavity 'rf' { at=160, l=0, volt=1, harmon=300, lag=0.5 } -- volt in MV
    local ring6 = sequence 'ring6' { refer='entry', l=161, nc*cell, rf }
    ring6.beam = ring.beam
    local t6 = twiss { sequence=ring6, chrom="6D" }
    printf("q1=%.6f q2=%.6f q3=%.6f dq1=%.4f dq2=%.4f\n",
            t6.q1, t6.q2, t6.q3, t6.dq1, t6.dq2)
                   -- q1=2.410686 q2=1.862671 q3=0.093371 dq1=1.0206 dq2=0.9860

The tunes of the same 161 m ring without the cavity are 2.412594 and 1.862671, i.e. the added drift of 1 m moves them from 2.40 and 1.85. The cavity changes only :math:`q_1`, by :math:`-1.9\cdot 10^{-3}`: it stands at a place where the dispersion is not zero, which couples the horizontal and the longitudinal motions.

Radiation
---------

With :literal:`radiate=true`, :var:`twiss` finds the closed orbit with the energy lost by radiation and restored by the cavity, and gives the equilibrium emittances :literal:`ex`, :literal:`ey` and :literal:`et`. The attribute :literal:`radint=true` adds the radiation integrals, hence the damping partition numbers :literal:`jx` and :literal:`je`.

.. code-block:: mad

    local tr = twiss { sequence=ring6, radiate=true, radint=true }
    printf("ex=%.4e et=%.4e jx=%.4f je=%.4f\n", tr.ex, tr.et, tr.jx, tr.je)
                              -- ex=4.9838e-07 et=2.8667e-06 jx=0.5547 je=2.4453

The energy lost between two cavities makes the orbit zigzag, the energy sawtooth: the command :doc:`taper <mad_cmd_taper>` scales the strengths along the ring to compensate it. The emittances are computed from the tracking and their limits are given in :doc:`Emittances <mad_cmd_emit>`.

Where to go next
----------------

:doc:`Elements <mad_gen_elements>` and :doc:`Sequences <mad_gen_sequence>` describe the lattices, :doc:`MADX <mad_gen_madx>` how to read the sequences of MAD-X, the Part II the commands, the Part III the physics behind them, and :literal:`help 'guide'` shows a similar script in the online help.
