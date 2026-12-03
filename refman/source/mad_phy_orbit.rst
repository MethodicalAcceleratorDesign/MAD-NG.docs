.. _ch.phy.orbit:

Orbit
=====

The closed orbit of a ring is the fixed point :math:`X_0 = \mathcal{M}(X_0)` of its one-turn map :math:`\mathcal{M}`, i.e. the orbit that closes on itself after one turn. The :doc:`cofind <mad_cmd_cofind>` command searches it on top of the :doc:`track <mad_cmd_track>` command, and the :doc:`correct <mad_cmd_correct>` command computes the corrector strengths that minimize its deviation at the monitors. The closed orbit is the reference of the optics computed by :doc:`twiss <mad_cmd_twiss>`.

Closed Orbit
------------

The closed orbit is searched by the Newton algorithm: starting from the initial coordinates :literal:`X0` (one closed orbit per object and per :literal:`deltap`), the command tracks one turn, computes the Jacobian :math:`R` of the one-turn map at the current orbit, and updates the orbit :math:`X_0 \leftarrow X_0 + \Delta X` with

.. math::

   (R - I)\,\Delta X = -(\mathcal{M}(X_0) - O_1 - X_0),

where :math:`O_1` is an optional final translation (attribute :literal:`O1`, e.g. to search a closed orbit with a given offset), up to the convergence or to the maximum number of iterations :literal:`coitr` (default: :const:`25`). The tolerance :literal:`cotol` (default: :const:`1e-8`) applies to the Newton step :math:`\Delta X` and not only to the residual, since :math:`(R-I)^{-1}` amplifies the residual when a tune is close to an integer, and the last step is applied.

The Jacobian comes from the linear part of the damaps tracked with the orbit (:literal:`mapdef=true`, default), i.e. exactly, or from the finite differences of six secondary particles per orbit with the step :literal:`costp` (default: :const:`1e-8`) times the norm of the orbit (:math:`\max(` :literal:`costp`, :literal:`cotol` :math:`)` at the origin) when :literal:`mapdef=false`. The damaps are truncated at order 1 during the search and restored after.

The dimension of the search depends on the one-turn map:

**4D**
	Without RF cavities (or with :literal:`nocavity=true`), the map does not depend on :math:`t`, the momentum :math:`p_t` is fixed by :literal:`deltap` and only the transverse coordinates :math:`(x, p_x, y, p_y)` are closed.

**6D**
	With RF cavities, all the coordinates are closed, and with :literal:`totalpath=true` the time translation in :math:`t` must preserve the phases of all active RF fields. The search uses multiples of the period of the lowest frequency and verifies them against the other active frequencies. The attribute :literal:`rfdf` of an object of :literal:`X0` shifts the RF frequencies by :math:`f(1+\text{rfdf})` and moves the closed orbit accordingly in :math:`p_t`.

The radiation is restricted to the damping model during the search, i.e. :literal:`radiate=true` gives the closed orbit with the energy lost by radiation, compensated by the RF cavities.

At the end, each object gets the status :literal:`"stable"` (converged, also for a rank deficient :math:`R-I` with a residual below :literal:`cotol`), :literal:`"singular"` (rank deficient :math:`R-I` with a larger residual, with a warning), :literal:`"unstable"` (not converged in :literal:`coitr` iterations, with a warning) or :literal:`"lost"` (lost during the search, with a warning), with its number of iterations in :literal:`coitr` and the rank of :math:`R-I` in :literal:`rank`. The objects are sorted by status, then by :literal:`id`.

Examples
--------

The following example searches the closed orbit of a small ring with an orbit corrector, i.e. the fixed point of the one-turn map found in 3 iterations with the Jacobian of the damap (:literal:`mapdef=true`), then the off-momentum closed orbit for :literal:`deltap=1e-3`, which adds the dispersion orbit:

.. code-block:: mad

    local sequence, beam, cofind in MAD
    local quadrupole, sbend, hkicker in MAD.element
    local printf in MAD.utility
    local pi in math
    local els = {}
    for c=0,3 do
      els[#els+1] = quadrupole('qf'..c) { at=10*c  , l=1, k1= 0.3 }
      els[#els+1] = sbend     ('ba'..c) { at=10*c+1, l=4, angle=pi/4 }
      els[#els+1] = quadrupole('qd'..c) { at=10*c+5, l=1, k1=-0.3 }
      els[#els+1] = sbend     ('bb'..c) { at=10*c+6, l=3.8, angle=pi/4 }
    end
    els[#els+1] = hkicker 'hk' { at=39.9, kick=1e-4 }       -- orbit corrector
    local seq = sequence 'ring' { l=40, refer='entry', els }
    seq.beam = beam { particle='positron', energy=1 }
    local tbl, mflw = cofind { sequence=seq, save=true }
    local m = mflw[1]
    printf("%s %s x=% .6e px=% .6e\n", m.status, tostring(m.coitr), m.x:get0(), m.px:get0())
                         -- stable 3 x=-1.090566e-03 px=-1.166414e-04
    printf("max|x|=%.6e\n", tbl.x:maxabs())     -- max|x|=1.090601e-03
    local tbl4, mflw4 = cofind { sequence=seq, deltap=1e-3 }
    printf("x(dp=1e-3)=% .6e pt=% .6e\n", mflw4[1].x:get0(), mflw4[1].pt:get0())
                         -- x(dp=1e-3)= 2.982157e-03 pt= 9.999999e-04

Dependence on the knobs
-----------------------

The closed orbit is searched for the nominal values of the knobs (parameters of the damaps). Its dependence on the knobs, as its dependence on :math:`p_t` (the dispersion), is given by the closed form :math:`\mathcal{A}_0` of the :doc:`normal form <mad_phy_nforms>` of the one-turn map tracked around it, to the order of the map. E.g. with the ring of the example above and the kick of its corrector as the knob:

.. code-block:: mad

    local track, damap in MAD
    local normal in MAD.gphys
    local X0 = damap { nv=6, mo=3, np=1, po=1, pn={'kk'} }
    seq.hk.kick = 0 + X0.kk                  -- the kick is a knob, nominal value 0
    local _, m = track { sequence=seq, X0=X0, observe=1 }
    local a0 = normal(m[1]).a_0:real()
    printf("dx/dk=%.6f dpx/dk=%.6f\n", a0.x:get'0000001', a0.px:get'0000001')
                                             -- dx/dk=-10.901327 dpx/dk=-1.165751
    seq.hk.kick = 1e-4                       -- restore the number

The centred differences of the closed orbits of :var:`cofind` for kicks of :math:`\pm h` give :const:`-10.9013173` for :math:`h=10^{-4}` and :const:`-10.9013248` for :math:`h=5\cdot 10^{-5}`, i.e. the limit :const:`-10.9013273` (:math:`h^2` law), the value of the normal form.

When the closed orbit depends on a knob, the terms of the map of higher order in the variables contribute to the terms in the knob. Hence the coefficients beyond the order of the variables are inexact, and a warning gives this order.

Orbit Correction
----------------

The :doc:`correct <mad_cmd_correct>` command computes the kicks :math:`\theta_j` of the correctors that minimize the orbit :math:`x_i` read at the monitors, i.e. :math:`\|x + R\,\theta\|`. The response matrix :math:`R` is built from the optical functions of a model (the *mtable* of :var:`twiss`), in the plane of the correction. For a ring of tune :math:`Q`,

.. math::

   R_{ij} = \frac{\sqrt{\beta_i\beta_j}}{2\sin\pi Q}\cos(2\pi|\mu_i-\mu_j| - \pi Q),

and for a line, a corrector acts on the monitors downstream only,

.. math::

   R_{ij} = \sqrt{\beta_i\beta_j}\sin 2\pi(\mu_i-\mu_j), \qquad \mu_i > \mu_j.

The system is solved by one of the methods of the :doc:`linear algebra <mad_mod_linalg>` module:

- :literal:`'LSQ'`, the least squares with all the correctors;
- :literal:`'SVD'`, the singular value decomposition, where the small singular values can be cut to limit the strengths of the correctors;
- :literal:`'MICADO'`, the selection of the few most efficient correctors (default).

The response is linear and uncoupled. It ignores the dispersion (change of the energy or of the RF frequency by the correctors), the coupling between the planes and the nonlinear part of the response, hence a large orbit, or a strong coupling, needs a few iterations of :var:`twiss` and :var:`correct`. See the attributes and an example in :doc:`Correct <mad_cmd_correct>`, and a machine with errors in the :doc:`Guide <mad_gen_guide>`.

Verified properties
-------------------

The closed orbits of :doc:`cofind <mad_cmd_cofind>` were checked against formulas independent of the search. The ring is made of 20 FODO cells with 40 sector bends of 2 m and :math:`\pi/20`, and quadrupoles of 0.5 m with :math:`k_1=\pm 0.6`, whose optics was checked against analytic matrices (see :ref:`Optics <sec.optics.verif>`):

- **Orbit of a kicker:** a thin kick :math:`\theta = 10^{-6}` gives the closed orbit

  .. math::

     x(s) = \theta\sqrt{\beta(s)\beta_k}\cos(2\pi|\mu(s)-\mu_k| - \pi Q)/(2\sin\pi Q)

  at all the rows to :math:`6.5\cdot 10^{-7}` (relative to the largest :math:`x=1.1\cdot 10^{-5}` m, kick at the end of the ring, protons of 2 GeV), growing linearly with :math:`\theta` (:math:`6.5\cdot 10^{-6}` for :math:`10^{-5}`), i.e. the second order in the kick.
- **Off momentum:** the orbit for :literal:`deltap` equals the dispersion times :math:`p_t` at all the rows, with a largest deviation of :math:`1.2\cdot 10^{-12}` m for :math:`\delta=10^{-6}` and :math:`1.2\cdot 10^{-8}` m for :math:`10^{-4}`, i.e. growing as :math:`\delta^2` (dispersion of order 2).
- **Energy loss:** with :literal:`radiate=true` and one RF cavity, the energy given by the cavity on the 6D closed orbit equals the energy lost per turn of Sands :math:`U_0 = C_\gamma E^4 I_2/2\pi` to :math:`2.7\cdot 10^{-6}` with one slice per element, and :math:`6.6\cdot 10^{-7}` with 8 slices (positrons of 3 GeV, cavity of 3 MV with :literal:`harmon=1` and :literal:`lag=0.5`, :math:`U_0 = 0.563` MeV).
- **RF frequency shift:** the momentum of the closed orbit for :literal:`rfdf` equals :math:`p_t = -\beta_0\,\text{rfdf}/\eta` with the slip factor :math:`\eta` = :literal:`alfap` :math:`-1/\gamma_0^2` of :var:`twiss`, to :math:`1.2\cdot 10^{-6}` (relative) for :math:`\text{rfdf}=10^{-7}` and :math:`1.2\cdot 10^{-5}` for :math:`10^{-6}` (protons of 2 GeV, thin cavity of 0.1 or 1 MV with :literal:`harmon=10` and :literal:`lag=0.5`), i.e. the deviation of order 2 grows linearly with the shift.
- **Synchronous phase:** in the ring of four cells with one RF cavity of the example of :doc:`Emittances <mad_cmd_emit>` (positrons of 1 GeV, :literal:`harmon=1`, :literal:`radiate=true`, 8 slices), the phase :math:`\phi_s = 2\pi\,\text{lag} - \omega t` seen by the 6D closed orbit at the cavity satisfies :math:`qV\sin\phi_s = U_0` of Sands to :math:`2.6\cdot 10^{-7}` (relative), with :math:`\phi_s = \pi - \arcsin(U_0/qV)` (stable phase above the transition) for :math:`V = 0.1` and :math:`0.5` MV, whatever :literal:`lag` (:const:`0.4` or :const:`0.45`): the lag of a single cavity only moves the time :math:`t` of the closed orbit, i.e. the position of the bunch. The momentum of the closed orbit after the cavity is :math:`p_t = U_0/(2E)` to :math:`6\cdot 10^{-6}`, i.e. the energy sawtooth of the uniform losses is centred on the reference energy.
