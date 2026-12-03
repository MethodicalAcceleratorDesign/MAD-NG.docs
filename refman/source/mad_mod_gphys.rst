Generic Physics
===============
.. _ch.mod.gphys:

This chapter describes the module :mod:`MAD.gphys`, which provides the physics functions used by the commands, mainly the normal forms of the one-turn maps (tunes, chromaticities, amplitude detuning, resonance driving terms), the optical functions of the normalizing maps, the conversions between damaps and :doc:`beta0 <mad_gen_beta0>` blocks, and the conversions of the momentum. The functions are retrieved from the module, e.g. :expr:`local normal, dp2pt in MAD.gphys`, and work for damaps of at least 6 variables, 6D or without change of :math:`p_t` (4D, 5D, with :math:`t` and :math:`p_t` as parameters), possibly with parameters (knobs).

Examples
--------

The following example computes the tune and the chromaticity of a FODO cell from the normal form, converts the momentum, and computes a beam size:

.. code-block:: mad

    local sequence, beam, track in MAD
    local dp2pt, pt2dp, normal in MAD.gphys
    local quadrupole in MAD.element
    local printf in MAD.utility
    local seq = sequence 'fodo' { l=10, refer='entry',
      quadrupole 'qf' { at=0, l=1, k1= 0.3 },
      quadrupole 'qd' { at=5, l=1, k1=-0.3 },
    }
    seq.beam = beam { particle='proton', energy=450 }
    local _, mflw = track { sequence=seq, mapdef=2, save=false }
    local nf = normal(mflw[1])                        -- one-turn map at order 2
    printf("%.6f %.6f\n", nf:q1(), nf:dq1())          -- 0.245889 -0.309930
    local beta = seq.beam.beta
    printf("%.10e\n", dp2pt(1e-3, beta))              -- 9.9999782845e-04
    printf("%.10e\n", pt2dp(dp2pt(1e-3, beta), beta)) -- 1.0000000000e-03

    local damap in MAD
    local beamsize in MAD.gphys
    local m = damap {xy=1}
    m.x = 2*m.x + 3*m.pt
    local sg, st = beamsize(m.x, {1e-3,2e-4,1e-3,2e-4,2e-3}, 1)
    print(sg, st) -- 0.002 0.002645751311... (sqrt(0.002^2+3e-6))


The following example computes the chromaticity of order 2, the amplitude detuning and an RDT of a FODO cell with sextupoles and an octupole:

.. code-block:: mad

    local sequence, beam, track, damap in MAD
    local normal in MAD.gphys
    local quadrupole, sextupole, multipole in MAD.element
    local printf in MAD.utility
    local seq = sequence 'fodo' { l=10, refer='entry',
      quadrupole 'qf' { at=0  , l=1  , k1= 0.3 },
      sextupole  'sf' { at=1.5, l=0.5, k2= 0.5 },
      multipole  'oc' { at=3  , knl={0,0,0,20} },
      quadrupole 'qd' { at=5  , l=1  , k1=-0.3 },
      sextupole  'sd' { at=6.5, l=0.5, k2=-0.8 },
    }
    seq.beam = beam { particle='proton', energy=450 }
    local _, mflw = track { sequence=seq, X0=damap{xy=3, pt=2}, save=false }
    local nf = normal(mflw[1])                     -- one-turn map at order 3
    printf("%.6f %.6f %.6f\n", nf:q1(), nf:dq1(), nf:dq1(2))
                                                   -- 0.245889 -0.309930 0.913150
    printf("%.6f %.6f\n", nf:anhx{1,0}, nf:anhy{0,1}) -- 12.255690 12.385333
    nf:analyse()
    print(nf:gnfu '3000')          -- 0.18948732362517+0.081823690509226i

Normal Forms
------------

.. function:: normal(m [,stop|rdts])

   Return the normal form of the one-turn damap :var:`m` (status :literal:`"Xset"` or :literal:`"Mset"`, e.g. the damap of :var:`track` with :literal:`mapdef` from the closed orbit, or the one-turn map of :var:`cofind`) computed with the method of PTC (E. Forest): :math:`\mathcal{M} = \mathcal{A}\,\mathcal{R}\,\mathcal{A}^{-1}` with :math:`\mathcal{A}` the normalizing map and :math:`\mathcal{R}` the amplitude dependent rotation in the phasors basis, which gives the tunes, the chromaticities and the amplitude detuning. The second argument stops the computation after the closed form (:literal:`'close'`, :math:`\mathcal{A}=\mathcal{A}_0` the fixed point) or after the linear normal form (:literal:`'linear'`, :math:`\mathcal{A}=\mathcal{A}_0\mathcal{A}_1`, also for the maps of order 1), or gives the *list* of the RDTs to compute. An error is raised if :var:`m` is neither a damap nor a normal form, has less than 6 variables, is a normalizing map (status :literal:`"Aset"`), or has non finite values (e.g. an overflow of the tracking), and a warning is emitted for inconsistent eigentunes. The damap must be expanded at the closed orbit, its constant part being taken as the orbit (kept in :literal:`nf.x0`) and the dependence of the closed orbit on the parameters being found by :func:`normal`. A damap does not keep its point of expansion: a map tracked from another point is analysed as if this point were its fixed point, without error nor warning, and whatever the order of the map. The condition is :math:`\mathcal{M}(z_0) = z_0` on :math:`x, p_x, y, p_y` (and :math:`t, p_t` in 6D), where :math:`z_0` is the start point kept by the caller, i.e. the constant part of the map after the turn equals its start point. :var:`twiss` ensures it, either by a measured search whose last Newton step below :literal:`cotol` is applied, or by a predicted stop checked by the one-turn map (attribute :literal:`copred` of :doc:`cofind <mad_cmd_cofind>`). For example, on a ring of 10 cells of 10 m for protons of 450 GeV (quadrupoles of 0.5 m with :literal:`k1` :math:`=\pm 0.6` m\ :sup:`-2`, sextupoles of 0.5 m with :literal:`k2` :math:`=1` and :math:`-2` m\ :sup:`-3`, bends of 3 m) with a kick of 20 µrad, i.e. a closed orbit of :math:`-1.6` mm at the start, the closed orbit of :var:`twiss` gives :math:`|\mathcal{M}(z_0)-z_0| = 6\times 10^{-16}`, while a map tracked from 0.1 mm, 1 mm and 3 mm off this orbit in :math:`x` shifts :math:`q_1` by :math:`-1.5\times 10^{-5}`, :math:`-1.2\times 10^{-4}` and :math:`-1.0\times 10^{-4}`, and :math:`\partial q_1/\partial J_x` by :math:`-0.03\%`, :math:`0.12\%` and :math:`3\%`, the same for the maps of order 3 and 5. The function :func:`is_nform` of :mod:`MAD.typeid` checks for a normal form.

The normal form :var:`nf` has the following fields:

**a**, **a_0**, **a_1**, **a_2**
	The normalizing map (a *cdamap*, :expr:`nf.a:real()` gives the damap), and its closed form, linear and nonlinear parts.

**x0**, **m0**
	The orbit and the one-turn map.

**q1_**, **q2_**, **q3_**
	The fractional eigentunes of the modes 1, 2 (in :math:`[0,1)`) and 3 (signed as PTC, positive above the transition energy, in :math:`[-0.5,0.5)`), :const:`0` for an unstable plane, i.e. hyperbolic (moduli of the pair differ) or, for a symplectic map, with a modulus above 1 (e.g. coupled instability, where the normalization of the mode does not exist). The (anti)damped planes of a map with radiation keep the phases of their eigenvalues.

**rk**, **nv**, **nn**
	The rank of the map, 4 if it does not change :math:`p_t` (4D, 5D) or 6, and the number of variables, without and with the parameters.

**anh**, **gnf**, **ham**
	The *table* of the amplitude dependent tune terms, and the generating function and the Hamiltonian (after :func:`analyse`).

and the following methods, where the orders in the actions and in :math:`p_t` are derivatives (including the factorials of the exponents), the orders of the knobs are Taylor coefficients (without the factorials), and a knob is given by its index or by a *string* of exponents of the knobs. Only :func:`q1`, :func:`q2`, :func:`q3` and :func:`copy` exist for the normal form of a damap of order 1 or stopped by :literal:`'linear'`, and only :func:`copy` when stopped by :literal:`'close'`:

.. function:: nf:q1([ord])
              nf:q2([ord])
              nf:q3([ord])

   Return the fractional tunes (eigentunes) of the modes 1, 2 and 3, and with :expr:`nf:q1{1, k}` the first order coefficient of the knob :var:`k`, e.g. :expr:`nf:q1{1, '20'}` for the quadratic term of the first of two knobs. The planes of the modes follow their eigenvectors. For the normal form stopped by :literal:`'linear'`, the terms of higher order or of the knobs, e.g. :expr:`nf:q1{2}` or :expr:`nf:q1{1, '1'}`, return :const:`0` with the warning :literal:`normal form: term <monomial> is not computed (linear normal form), 0 returned`, and for a damap of order 1 with the warning of the terms beyond the orders of the map.

.. function:: nf:dq1([ord])
              nf:dq2([ord])
              nf:dq3([ord])

   Return the chromaticities of order :var:`ord` (default: :const:`1`) in :math:`p_t`, i.e. the derivatives :math:`\partial^o q/\partial p_t^o`, and with :expr:`nf:dq1{o, k}` with the knob :var:`k`. The damap must be of order :math:`\geq o+1` (and :literal:`pt` :math:`\geq o`), otherwise :const:`0` is returned with a warning (:const:`0` without warning for the 6D maps), see :ref:`Orders of the Map <sec.nform.orders>`.

.. function:: nf:anhx{i, j, k [,knob]}
              nf:anhy{i, j, k [,knob]}
              nf:anht{i, j, k [,knob]}

   Return the coefficients of the amplitude detuning of the tunes :math:`q_1`, :math:`q_2`, :math:`q_3` for the orders :var:`i`, :var:`j` in the actions of the planes :math:`x`, :math:`y`, and :var:`k` in the action of the plane :math:`t` (6D) or in :math:`p_t` (4D, 5D: chromatic detuning), with the knob monomial as 4th item. The damap must be of order :math:`\geq 2(i+j+k)+1` (6D), respectively :math:`\geq 2(i+j)+k+1`, otherwise :const:`0` is returned with a warning. The actions follow the convention of PTC, i.e. twice the Courant-Snyder actions.

.. function:: nf:analyse([kind] [,a [,nq]])

   Compute the generating function (:literal:`'gnf'`), or the generating function and the Hamiltonian (:literal:`'ham'` or :literal:`'all'`, default), of the normalizing map :var:`a` with the planes rotated by :var:`nq` quarters of turn, and return the normal form, a copy for :var:`a` if given (default: :literal:`nf.a`, the generating function being computed once). The amplitude detuning is computed by :func:`normal` (:literal:`'anh'` computes nothing more). Only the nonlinear terms of degree :math:`\geq 3` are stored, the linear coupling terms :literal:`f1001` and :literal:`f1010` being given by :var:`twiss` with :literal:`coupling=true` (or :func:`optfun`).

.. function:: nf:gnfu(ms [,ki [,ko]])
              nf:haml(ms [,ki [,ko]])

   Return the complex resonance driving term of the generating function, respectively the Hamiltonian term, of the monomial :var:`ms` (e.g. :literal:`'3000'`, :literal:`'2100'`, :literal:`'210000'`), with the knob :var:`ki` of order :var:`ko`, or :const:`0` if absent. The damap must be of order :math:`\geq` the degree of :var:`ms`, and of total order :math:`\geq` this degree plus :var:`ko`, otherwise :const:`0` is returned with a warning. The command :var:`twiss` uses them to propagate the RDTs along the lattice (attribute :literal:`trkrdt`).

.. function:: nf:optfun(name [,ki [,ko]] [,mt])
              nf:copy([a])

   Return the optical function :var:`name` of the normalizing map with the names of the attribute :literal:`trkopt` of :var:`twiss` (e.g. :literal:`'beta11_'`, :literal:`'mu1-000001'`), as partial derivatives including the factorials of the monomials, with the knob :var:`ki` of order :var:`ko`, where :var:`mt` is a *table* caching the intermediate results. The method :func:`copy` copies the normal form for another normalizing map :var:`a`.

Optical Functions
-----------------

.. function:: optfun(a, name [,...])

   Return the optical function :var:`name` of the normalizing map :var:`a`, see the attribute :literal:`trkopt` of :var:`twiss`.

.. function:: bet2map(b0, m)
              map2bet(m [,b0])
              map2bet(m [,rank] [,cplg] [,beta] [,sdir])

   Convert a :doc:`beta0 <mad_gen_beta0>` block to a normalizing map, respectively the inverse, with the cumulated phases if :var:`b0` is given, otherwise in a new beta0 block created with the attributes :literal:`rank`, :literal:`cplg`, :literal:`beta` and :literal:`sdir`.

.. function:: unroll(m, roll [,r_])

   Return the damap :var:`m` expressed in a frame rolled by the angle :var:`roll` (tilt of an element), with its outputs :math:`x, y` and :math:`p_x, p_y` rotated back to the laboratory frame (into :var:`r_` if given). The inputs are already in the laboratory frame.

The optical functions, the dispersions, the chromaticities, the coupling and the radiation integrals computed by these functions are checked against analytic transfer matrices and an independent eigen decomposition, see :ref:`Verification <sec.optics.verif>` in the chapter :doc:`Optics <mad_phy_optics>`.

The functions :func:`phasor`, :func:`chr2bet` (chromatic functions by finite difference), :func:`syn2bet` (synchrotron radiation integrals) and the lists of names :literal:`ofname`, :literal:`ofcname`, :literal:`ofhname`, :literal:`ofchname` (optical functions saved by :var:`twiss` without or with coupling and chromatic functions) are used by :var:`twiss`.

Beam Sizes
----------

.. function:: beamsize(x, sig [,mo])

   Return two rms values of the GTPSA :var:`x`: first at :math:`p_t=0`, then including a uniform distribution of :math:`p_t` of full width :literal:`sig[5]`, where the transverse variables :math:`x, p_x, y, p_y` are independent centred Gaussians of rms :literal:`sig[1..4]`, :math:`t=0` and the constant orbit is excluded. With :var:`mo`, the terms through that order are included; without :var:`mo`, two *lists* give the results at each order from 1 to the order of :var:`x`.

.. function:: beamsize_tbl(m, sig [,p])

   Return the same results for the coordinates of the damap :var:`m` per order, including :math:`p_x` and :math:`p_y` if :var:`p` is :const:`true`.

Momentum
--------

.. function:: dp2pt(dp, beta0)
              pt2dp(pt, beta0)

   Return :math:`p_t = \Delta E/(P_0c)` from the relative momentum deviation :math:`\delta_p = \Delta P/P_0`, respectively the inverse, for the reference :math:`\beta_0`.

.. function:: pt2beta(pt, beta0)

   Return the relativistic :math:`\beta` of the particle of energy deviation :math:`p_t`.

.. function:: tw2dp(mtbl)

   Convert in place the twiss *mtable* from derivatives with respect to :math:`p_t` to derivatives with respect to :math:`\delta`, using :math:`d^kp_t/d\delta^k` at the :math:`p_t` of each row (:math:`dp_t/d\delta = \beta`), and return it. The first derivatives :literal:`dx`, :literal:`dpx`, :literal:`dy`, :literal:`dpy`, :literal:`dmu1` to :literal:`dmu3`, :literal:`Dx` to :literal:`Dpy`, :literal:`wx`, :literal:`wy` and the chromaticities :literal:`dq1` to :literal:`dq3` of the header (at the initial :math:`p_t` of each damap) are multiplied by :math:`\beta`, the halves of the second derivatives :literal:`ddx` to :literal:`ddpy` become :math:`\beta^2 dd + \frac{1}{2}\frac{d^2p_t}{d\delta^2} d`, :literal:`sigt` and :literal:`sigpt` become the rms of :math:`\ell = (t-t_0)\beta` and :math:`\delta`, and in 6D :literal:`beta31` to :literal:`beta33` and :literal:`gama31` to :literal:`gama33` are multiplied by :math:`\beta^2` and :math:`1/\beta^2`. The parametric optical functions of :literal:`trkopt` are converted with their orders in :math:`p_t` (Faà di Bruno), the lower orders of the same function must be in :literal:`trkopt`; a function of a 6D map with exponents is not convertible. The other columns and fields are unchanged, e.g. :literal:`alfap` and :literal:`etap` are already per relative momentum. The field :literal:`dpder` of the header is set to :const:`true`. It is an error if the *mtable* is empty or already converted, if the particle or the energy of the beam of the twiss differ from the header, or if it contains RDTs (:literal:`trkrdt`), normal forms (:literal:`saveanf`) or maps (:literal:`savemap`).

Particles and Map Flows
-----------------------

.. function:: par2vec(X [,V])
              vec2par(V [,X])

   Convert the coordinates :literal:`{x,px,y,py,t,pt}` (a *list* or a *mappable* with these keys, which have the priority, the missing coordinates being :const:`0`, or a *number* for all the coordinates) to a *vector* (:var:`V` if given), respectively the inverse (into :var:`X` if given).

.. function:: msort(mflw [,cmp])
              mcmp(ma, mb)

   Sort the particles and the damaps of the map flow with the ordering function :var:`cmp` (default: :func:`mcmp`), and set :literal:`mflw.npar` to the number of objects still tracked; respectively compare two objects by the rank of their status given by the *table* :literal:`mrnk` (:literal:`Xset`, :literal:`Mset`, :literal:`Aset` and :literal:`stable` first, then :literal:`unstable`, :literal:`singular` and :literal:`lost`), then by :literal:`id`.

.. function:: mchklost(mtbl, ...)

   Return :var:`mtbl` followed by the other arguments if no particle was lost in the *mtable* :var:`mtbl` (:literal:`lost` of the header is :const:`0`), otherwise :const:`nil` followed by the other arguments, also if :var:`mtbl` is :const:`nil` (command not completed), e.g. to stop a :doc:`match <mad_cmd_match>` command.

.. function:: melmcol(mtbl, cols)

   Add to the *mtable* the generated columns :var:`cols` of the attributes of the elements (:const:`0` for the implicit drifts), e.g. :literal:`'angle'`, or the integrated strengths :literal:`'k0l'` to :literal:`'k6l'` and :literal:`'k0sl'` to :literal:`'k6sl'` (:math:`k_n l` plus the thin multipole :literal:`knl[n+1]`, respectively :literal:`ksl[n+1]`), and :literal:`'ksl'` for the solenoids (:literal:`ks*l+ksi`), and return the *mtable*. The key of an item of :var:`cols` gives the name of the column.

Eigen Systems
-------------

.. function:: get_eigval(M, V, W)

   Return the *cvector* :var:`W` filled with the eigenvalues of the 4D or 6D one-turn matrix :var:`M` computed from the pairs of eigenvectors in the columns of the matrix :var:`V` (real and imaginary parts).

.. function:: make_stable(M)
              make_symp(M)

   Set to zero in place the transverse coupling blocks of the one-turn matrix :var:`M` if all their terms are below :literal:`stab_tol` (numerical noise, e.g. equal tunes without coupling), unless :literal:`MAD.option.dontstab`, respectively symplectify :var:`M` in place (method of L. Healey) when its symplectic deviation is between :literal:`symp_tol` and :literal:`damp_tol`, see the tolerances below.

.. function:: has_dpt(m [,tol])
              has_cpl(M [,tol])

   Return :const:`true` if the 6th row of the linear part of the matrix or damap :var:`m` differs from the identity by more than :var:`tol` (default: :literal:`dpt_tol`), i.e. the map changes :math:`p_t` (6D), :const:`false` for a matrix smaller than 6 (a damap must have at least 6 variables), respectively if a term of the transverse coupling blocks of the 4D or 6D matrix :var:`M` is :math:`\geq` :var:`tol` (default: :literal:`cplg_tol`).

The functions :func:`degen_eigen`, :func:`order_eigen`, :func:`norml_eigen`, :func:`phase_eigen` and :func:`is_eigsys` handle the degenerated eigenvalues, the assignment of the eigenvectors to the modes (planes, see :literal:`MAD.option.eigen123`), their normalization and their phases.

Tolerances
----------

The tolerances of the module are in the *table* :literal:`MAD.gphys.tol`, e.g. :literal:`symp_tol` (default: :const:`1e-12`) and :literal:`damp_tol` (default: :const:`1e-8`), i.e. :func:`make_symp` symplectifies the map when its symplectic deviation is between these two values, a larger deviation meaning a damped map, e.g. with radiation (the option :literal:`MAD.option.dontsymp` disables the symplectification). The function :func:`normal` applies :func:`make_stable` and :func:`make_symp` to a copy of the linear part of the one-turn map before computing its eigenvectors, the damap itself being unchanged. The other tolerances are:

- :literal:`damp_tol` also separates the damped maps, whose tunes are the phases of the eigenvalues, from the symplectic ones, the pairs of eigenvalues whose moduli differ by more than :literal:`damp_tol` (relative) being hyperbolic (tune :const:`0`), and a modulus above :math:`1+` :literal:`damp_tol` emitting the warning "unstable motion in plane".
- :literal:`stab_tol` (:const:`1e-16`): the transverse coupling blocks are set to zero if all their terms are below it, i.e. only the numerical noise of equal tunes without coupling is removed.
- :literal:`cplg_tol` (:const:`1e-14`): below this coupling ratio of the normalizing map, the optical functions use the uncoupled formulas.
- :literal:`ofun_tol` (:const:`1e-14`): the :math:`\alpha`, :math:`\beta`, :math:`\gamma` of :func:`map2bet` below it are set to :const:`0`.
- :literal:`degn_tol` (:const:`1e-12`): the eigenvalues closer than it are degenerate.
- :literal:`pha_tol` (:const:`1e-12`): a phase advance within it of a half turn is taken as an exact half turn, alternately :math:`-1/2` and :math:`+1/2`.
- :literal:`dpt_tol` (:const:`1e-12`): the threshold of :func:`has_dpt`, see above.
